import re
import tempfile
from collections.abc import Mapping
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

from skaldr.errors import ConnectorError, CreatedButUnfinishedError, ItemNotFoundError, WriteRejectedError
from skaldr.export.notion import render_notion_regions
from skaldr.export.tree import LoweredDocument
from skaldr.export_targets import ExportTarget
from skaldr.models import Report, Section
from skaldr.publish import ConnectorRegistry, ContentLimit
from skaldr.publish.connector import NO_SECTION_DEFAULTS, SectionDefaults, WriteGranularity
from skaldr.publish.content import COVER, FIELDS, ICON, ItemContent, Part, section_part
from skaldr.publish.drafts import Authored, ItemDraft, TargetDraft, draft_targets, load_authored
from skaldr.publish.engine import ApplyOutcome, apply_publish, prepare_publish
from skaldr.publish.ownership import (
    Ownership,
    refuse_to_archive_an_item_skaldr_does_not_own,
    refuse_unstamped_content_skaldr_did_not_write,
)
from skaldr.publish.state import PublishState
from skaldr.publish.transport import (
    AddSection,
    Archive,
    ContentWrite,
    FieldsWrite,
    ItemLink,
    LinksWrite,
    NewItem,
    RawSections,
    Release,
    RemoteItem,
    RemoveSection,
    SectionRequest,
    ShownLink,
    Stamp,
    is_unset,
)
from skaldr.publish_block import JiraTarget, NotionTarget, TargetBase, notion_page_id
from skaldr.publish_block.target import JsonFields
from tests.factories.export_factory import API_BADGES, write_report
from tests.factories.report_factory import NOTION_PAGE_URL, make_report

DOC_ID = "garden-handbook"
OTHER_DOC_ID = "kitchen-rota"
TARGET_LABEL = "notion page 0123456789abcdef0123456789abcdef"
INTO_LABEL = f"{TARGET_LABEL} (written into)"
REFUSED_WRITE = "the service refused the write"
DROPPED_AFTER_WRITE = "the connection dropped after the service took the write"
LOST_WRITE = "the connection dropped before the service saw the write"
UNFINISHED_CREATE = "the service created the item but the read back failed:"
COMMENT_MARKER = re.compile(r'<span discussion-urls="[^"]*">(.*?)</span>')
SPAN_COLOR = re.compile(r'(<span[^>]*?) color="[^"]*"')
FAKE_ITEM_ADDRESS = "https://items.example.com/"
INTRO_KEY = "block 2c7116fc"
NEW_INTRO_KEY = "block e976d1ce"


def make_garden_blocks(**changes: str) -> list[dict[str, Any]]:
    return [
        {"type": "text", "body": changes.get("intro", "Welcome to the garden.")},
        {
            "type": "section",
            "id": "tools",
            "title": changes.get("tools_title", "Tools"),
            "collapsed": False,
            "blocks": [
                {"type": "badge_row", "items": [{"key": "API"}]},
                {"type": "list", "items": [changes.get("tools", "Spade.")]},
            ],
        },
        {
            "type": "section",
            "id": "planting",
            "title": "Planting",
            "collapsed": False,
            "blocks": [{"type": "text", "body": changes.get("planting", "Sow in spring.")}],
        },
    ]


def make_notion_publish(**target: Any) -> dict[str, Any]:
    return {
        "doc_id": DOC_ID,
        "targets": [{"to": "notion", "where": {"parent_page": NOTION_PAGE_URL}, **target}],
    }


def make_garden_meta(**changes: Any) -> dict[str, Any]:
    return {"title": "Garden handbook", "subtitle": ["For new members"], "toc": True, **changes}


def make_garden_report(
    publish: dict[str, Any] | None = None, blocks: list[dict[str, Any]] | None = None, **overrides: Any
) -> dict[str, Any]:
    return make_report(
        **{
            "meta": make_garden_meta(),
            "badges": API_BADGES,
            "publish": publish if publish is not None else make_notion_publish(split=["tools"]),
            "blocks": blocks if blocks is not None else make_garden_blocks(),
            **overrides,
        }
    )


def authored_from(data: Mapping[str, object]) -> Authored:
    with tempfile.TemporaryDirectory() as directory:
        return load_authored(write_report(Path(directory), dict(data)))


def authored_garden(**overrides: Any) -> Authored:
    return authored_from(make_garden_report(**overrides))


def write_garden_report(directory: Path, **overrides: Any) -> Path:
    return write_report(directory, make_garden_report(**overrides))


def without_links(state: PublishState) -> PublishState:
    targets = {
        label: target.model_copy(
            update={
                "document": None
                if target.document is None
                else target.document.model_copy(update={"links": ()}),
                "sections": {
                    section: item.model_copy(update={"links": ()})
                    for section, item in target.sections.items()
                },
            }
        )
        for label, target in state.targets.items()
    }
    return state.model_copy(update={"targets": targets})


def _without_comment_markers(text: str) -> str:
    return COMMENT_MARKER.sub(r"\1", text)


@dataclass
class FakeItem:
    title: str
    raw_sections: dict[str, str]
    fields: JsonFields
    stamp: Stamp | None
    parent_id: str | None
    revision: int
    archived: bool = False
    children: tuple[str, ...] = ()
    reported_set_properties: tuple[str, ...] | None = None
    icon: str | None = None
    cover: str | None = None
    links: tuple[ShownLink, ...] = ()

    @property
    def set_properties(self) -> tuple[str, ...]:
        if self.reported_set_properties is not None:
            return self.reported_set_properties
        return tuple(name for name, value in self.fields.items() if not is_unset(value))

    @property
    def content(self) -> ItemContent:
        sections = {key: _without_comment_markers(text) for key, text in self.raw_sections.items()}
        return ItemContent(
            title=self.title, sections=sections, fields=self.fields, icon=self.icon, cover=self.cover
        )


@dataclass(frozen=True)
class HandEdit:
    item_id: str
    revision: int
    part: Part
    field_names: tuple[str, ...] = ()


@dataclass
class FakeTransport:
    reads_list_fields_reversed: bool = False
    strips_trailing_whitespace: bool = False
    reads_cleared_fields_as_null: bool = False
    drops_unset_fields: bool = False
    ignores_span_colors: bool = False
    service_fields: JsonFields = field(default_factory=JsonFields)
    items: dict[str, FakeItem] = field(default_factory=dict[str, FakeItem])
    calls: list[tuple[str, ...]] = field(default_factory=list[tuple[str, ...]])
    hand_edits: list[HandEdit] = field(default_factory=list[HandEdit])
    closes: int = 0
    _revision: int = 0
    _items_made: int = 0
    _writes: int = 0
    _failing_write: int | None = None
    _dropping_after_write: int | None = None
    _losing_write: int | None = None
    _landing_one_section_of: int | None = None
    _landing_part_of_release: int | None = None
    _creating_into_without_a_stamp: bool = False
    _leaving_unfinished: int | None = None
    _editing_during_write: tuple[str, str, str] | None = None
    _unstamping_during_write: str | None = None

    def leave_a_create_unfinished(self, count_from_now: int) -> None:
        self._leaving_unfinished = self._writes + count_from_now

    def land_part_of_the_next_release(self, after_writes: int = 0) -> None:
        self._landing_part_of_release = self._writes + after_writes + 1

    def land_the_next_create_into_without_its_stamp(self) -> None:
        self._creating_into_without_a_stamp = True

    def seed(
        self,
        item_id: str,
        title: str,
        doc_id: str | None,
        sections: dict[str, str] | None = None,
        *,
        children: tuple[str, ...] = (),
        fields: JsonFields | None = None,
        set_properties: tuple[str, ...] | None = None,
    ) -> None:
        stamp = None if doc_id is None else Stamp(doc_id, None)
        self._items_made += 1
        self.items[item_id] = FakeItem(
            title,
            dict(sections or {}),
            dict(fields or {}),
            stamp,
            None,
            self._bump(),
            children=children,
            reported_set_properties=set_properties,
        )

    def fail_on_write(self, count_from_now: int) -> None:
        self._failing_write = self._writes + count_from_now

    def drop_the_connection_after_write(self, count_from_now: int) -> None:
        self._dropping_after_write = self._writes + count_from_now

    def lose_the_next_write(self) -> None:
        self._losing_write = self._writes + 1

    def land_only_the_first_section_of_the_next_content_write(self) -> None:
        self._landing_one_section_of = self._writes + 1

    def stop_failing(self) -> None:
        self._failing_write = None
        self._dropping_after_write = None
        self._losing_write = None
        self._landing_one_section_of = None
        self._landing_part_of_release = None
        self._creating_into_without_a_stamp = False
        self._leaving_unfinished = None

    def comment_on(self, item_id: str, key: str) -> None:
        item = self.items[item_id]
        first, _, rest = item.raw_sections[key].partition("\n")
        item.raw_sections[key] = f'<span discussion-urls="discussion://1">{first}</span>\n{rest}'

    def edit_section_by_hand(self, item_id: str, key: str, text: str) -> None:
        self.items[item_id].raw_sections[key] = self._stored(text)
        self.report_an_edit_without_changing_content(item_id, section_part(key))

    def delete_section_by_hand(self, item_id: str, key: str) -> None:
        del self.items[item_id].raw_sections[key]
        self.report_an_edit_without_changing_content(item_id, section_part(key))

    def delete_item_by_hand(self, item_id: str) -> None:
        del self.items[item_id]

    def stamp_by_hand(self, item_id: str, stamp: Stamp | None) -> None:
        self.items[item_id].stamp = stamp

    def empty_item_by_hand(self, item_id: str, blank_line: str | None = None) -> None:
        item = self.items[item_id]
        item.raw_sections = {} if blank_line is None else {"blank": blank_line}
        item.stamp = None
        item.revision = self._bump()

    def fill_a_page_left_empty(self, item_id: str, request: NewItem, /) -> RemoteItem:
        self._refuse_a_stale_layout(item_id, request.into_raw_sections)
        self._write(("fill", item_id))
        item = self.items[item_id]
        content = self.comparable_form(request.content)
        item.title = content.title
        item.raw_sections = dict(content.sections)
        item.fields = self._kept_fields({**item.fields, **content.fields})
        item.icon = content.icon or item.icon
        item.cover = content.cover or item.cover
        item.stamp = request.stamp
        item.revision = self._bump()
        return self._after_write(item_id)

    def set_icon_by_hand(self, item_id: str, icon: str | None) -> None:
        self.items[item_id].icon = icon
        self.report_an_edit_without_changing_content(item_id, ICON)

    def set_cover_by_hand(self, item_id: str, cover: str | None) -> None:
        self.items[item_id].cover = cover
        self.report_an_edit_without_changing_content(item_id, COVER)

    def edit_fields_by_hand(self, item_id: str, fields: JsonFields) -> None:
        item = self.items[item_id]
        names = {*item.fields, *fields}
        changed = tuple(sorted(name for name in names if item.fields.get(name) != fields.get(name)))
        item.fields = fields
        item.revision = self._bump()
        self.hand_edits.append(HandEdit(item_id, item.revision, FIELDS, changed))

    def report_an_edit_without_changing_content(self, item_id: str, part: Part) -> None:
        item = self.items[item_id]
        item.revision = self._bump()
        names = tuple(item.fields) if part == FIELDS else ()
        self.hand_edits.append(HandEdit(item_id, item.revision, part, names))

    def writes(self) -> list[tuple[str, ...]]:
        return [call for call in self.calls if call[0] not in ("read", "edits_since", "read_links")]

    def link_by_hand(self, item_id: str, links: tuple[ShownLink, ...]) -> None:
        self.items[item_id].links = links

    def item_link(self, item_id: str, title: str, /) -> ItemLink:
        return ItemLink(f"{FAKE_ITEM_ADDRESS}{item_id}", title)

    def read_links(self, item_id: str, stamp: Stamp, /) -> tuple[ShownLink, ...]:
        self.calls.append(("read_links", item_id))
        item = self.items.get(item_id)
        if item is None or item.archived:
            raise ItemNotFoundError(f"{item_id} is not on the service")
        return item.links if item.stamp == stamp else ()

    def _refuse_another_stamp(self, item_id: str, stamp: Stamp) -> None:
        held = self.items[item_id].stamp
        if held is not None and held != stamp:
            raise WriteRejectedError(f"{item_id} is not stamped with {stamp.named}")

    def write_links(self, item_id: str, request: LinksWrite, /) -> tuple[ShownLink, ...]:
        item = self.items[item_id]
        self._refuse_another_stamp(item_id, request.stamp)
        if request.changes_nothing:
            return item.links
        self._write(("write_links", item_id, *(link.title for link in request.links)))
        item.stamp = request.stamp
        item.links = request.links
        self._drop_the_connection_if_asked()
        return item.links

    def forget_calls(self) -> None:
        self.calls.clear()

    def comparable_draft(self, content: ItemContent, /) -> ItemContent:
        return self.comparable_form(content)

    def comparable_form(self, content: ItemContent, /) -> ItemContent:
        sections = {key: self._in_read_form(self._stored(text)) for key, text in content.sections.items()}
        return content.model_copy(update={"sections": sections})

    def read_item(self, item_id: str, _keyed_like: ItemContent, /) -> RemoteItem:
        self.calls.append(("read", item_id))
        if item_id not in self.items or self.items[item_id].archived:
            raise ItemNotFoundError(f"{item_id} is not on the service")
        remote = self._remote(item_id)
        if not self.reads_list_fields_reversed:
            return remote
        comparable = remote.comparable
        reversed_fields: JsonFields = {
            name: list(reversed(value)) if isinstance(value, list) else value
            for name, value in comparable.fields.items()
        }
        return replace(remote, comparable=comparable.model_copy(update={"fields": reversed_fields}))

    def create_item(self, request: NewItem, /) -> RemoteItem:
        self._write(("create", request.content.title, request.parent_id or "", request.into_id or ""))
        content = self.comparable_form(request.content)
        if request.into_id is not None:
            self._refuse_a_stale_layout(request.into_id, request.into_raw_sections)
            existing = self.items[request.into_id]
            existing.title = content.title
            existing.raw_sections = dict(content.sections)
            existing.fields = self._kept_fields({**existing.fields, **content.fields})
            existing.icon = content.icon or existing.icon
            existing.cover = content.cover or existing.cover
            existing.revision = self._bump()
            if self._creating_into_without_a_stamp:
                raise ConnectorError(DROPPED_AFTER_WRITE)
            existing.stamp = request.stamp
            return self._after_write(request.into_id)
        item_id = self._new_item_id()
        self.items[item_id] = FakeItem(
            content.title,
            dict(content.sections),
            self._kept_fields({**self.service_fields, **content.fields}),
            request.stamp,
            request.parent_id,
            self._bump(),
            icon=content.icon,
            cover=content.cover,
        )
        if self._writes == self._leaving_unfinished:
            raise CreatedButUnfinishedError(f"{UNFINISHED_CREATE} {item_id}", item_id)
        return self._after_write(item_id)

    def _refuse_unstamped_content_skaldr_did_not_write(self, item_id: str, ownership: Ownership) -> None:
        remote = self._remote(item_id)
        if remote.stamp is None:
            refuse_unstamped_content_skaldr_did_not_write(item_id, remote.held, ownership, "write to")

    def write_section(self, item_id: str, request: SectionRequest, /) -> RemoteItem:
        change = request.change
        self._refuse_unstamped_content_skaldr_did_not_write(item_id, request.ownership)
        self._write(("write_section", item_id, change.key))
        self._refuse_a_stale_layout(item_id, request.raw_sections)
        item = self.items[item_id]
        sections = dict(item.raw_sections)
        if not isinstance(change, AddSection):
            if sections.get(change.key) != change.raw_current:
                raise WriteRejectedError(f"no matches found for section {change.key}")
            del sections[change.key]
        if not isinstance(change, RemoveSection):
            pairs = list(sections.items())
            at = 0 if change.follows is None else list(sections).index(change.follows) + 1
            sections = dict([*pairs[:at], (change.key, self._stored(change.text)), *pairs[at:]])
        item.raw_sections = sections
        item.stamp = item.stamp or request.stamp
        item.revision = self._bump()
        return self._after_write(item_id)

    def write_content(self, item_id: str, request: ContentWrite, /) -> RemoteItem:
        self._refuse_unstamped_content_skaldr_did_not_write(item_id, request.ownership)
        self._write(("write_content", item_id))
        self._refuse_a_stale_layout(item_id, request.raw_sections)
        item = self.items[item_id]
        stored = {key: self._stored(text) for key, text in request.sections.items()}
        if self._writes == self._landing_one_section_of:
            changed = next(key for key, text in stored.items() if item.raw_sections.get(key) != text)
            item.raw_sections = {**item.raw_sections, changed: stored[changed]}
            item.revision = self._bump()
            raise ConnectorError(DROPPED_AFTER_WRITE)
        item.raw_sections = stored
        item.stamp = item.stamp or request.stamp
        item.revision = self._bump()
        return self._after_write(item_id)

    def write_fields(self, item_id: str, request: FieldsWrite, /) -> RemoteItem:
        title = ("title",) if request.changes_the_title else ()
        changed = tuple(f"set {name}" for name in sorted(request.changed_fields))
        cleared = tuple(f"clear {name}" for name in sorted(request.cleared_fields))
        icon = (f"icon {request.icon}",) if request.changes_the_icon else ()
        cover = (f"cover {request.cover}",) if request.changes_the_cover else ()
        self._refuse_unstamped_content_skaldr_did_not_write(item_id, request.ownership)
        self._write(("write_fields", item_id, *title, *changed, *cleared, *icon, *cover))
        item = self.items[item_id]
        self._refuse_another_stamp(item_id, request.stamp)
        item.stamp = request.stamp
        nulled: JsonFields = (
            dict.fromkeys(request.cleared_fields) if self.reads_cleared_fields_as_null else {}
        )
        kept = {name: value for name, value in item.fields.items() if name not in request.cleared_fields}
        item.fields = self._kept_fields({**kept, **nulled, **request.changed_fields})
        item.title = request.title
        item.icon = request.icon if request.changes_the_icon else item.icon
        item.cover = request.cover if request.changes_the_cover else item.cover
        item.revision = self._bump()
        return self._after_write(item_id)

    def close(self) -> None:
        self.closes += 1

    def editor_name(self, user_id: str, /) -> str:
        return user_id

    def archive_item(self, item_id: str, request: Archive, /) -> None:
        remote = self._remote(item_id)
        refuse_to_archive_an_item_skaldr_does_not_own(
            item_id, remote.doc_id, remote.held, request.stamp.doc_id, request.ownership
        )
        self._write(("archive", item_id))
        self.items[item_id].archived = True
        self._drop_the_connection_if_asked()

    def release_item(self, item_id: str, request: Release, /) -> None:
        self._write(("release", item_id))
        self._refuse_a_stale_layout(item_id, request.raw_sections)
        item = self.items[item_id]
        item.raw_sections = {}
        if self._writes == self._landing_part_of_release:
            item.revision = self._bump()
            raise ConnectorError(DROPPED_AFTER_WRITE)
        item.fields = {name: value for name, value in item.fields.items() if name not in request.field_names}
        item.icon = None if request.clears_icon else item.icon
        item.cover = None if request.clears_cover else item.cover
        item.stamp = None
        item.links = ()
        item.revision = self._bump()
        self._drop_the_connection_if_asked()

    def parts_edited_after(
        self, item_id: str, marker: str | None, keyed_like: ItemContent, /
    ) -> tuple[Part, ...]:
        self.calls.append(("edits_since", item_id))
        since = int(marker or "0")
        return tuple(
            edit.part
            for edit in self.hand_edits
            if edit.item_id == item_id
            and edit.revision > since
            and (edit.part != FIELDS or any(name in keyed_like.fields for name in edit.field_names))
            and (edit.part != ICON or keyed_like.icon is not None)
            and (edit.part != COVER or keyed_like.cover is not None)
        )

    def _stored(self, text: str) -> str:
        return text.rstrip() if self.strips_trailing_whitespace else text

    def _in_read_form(self, text: str) -> str:
        return SPAN_COLOR.sub(r"\1", text) if self.ignores_span_colors else text

    def _kept_fields(self, fields: JsonFields) -> JsonFields:
        if not self.drops_unset_fields:
            return fields
        return {name: value for name, value in fields.items() if not is_unset(value)}

    def _refuse_a_stale_layout(self, item_id: str, raw_sections: RawSections) -> None:
        if list(raw_sections.items()) != list(self.items[item_id].raw_sections.items()):
            raise WriteRejectedError(f"the layout skaldr sent for {item_id} is not the one on the service")

    def _write(self, call: tuple[str, ...]) -> None:
        self._writes += 1
        if self._writes == self._failing_write:
            raise WriteRejectedError(REFUSED_WRITE)
        if self._writes == self._losing_write:
            raise ConnectorError(LOST_WRITE)
        self.calls.append(call)

    def _drop_the_connection_if_asked(self) -> None:
        if self._writes == self._dropping_after_write:
            raise ConnectorError(DROPPED_AFTER_WRITE)

    def edit_by_hand_during_the_next_write(self, item_id: str, key: str, text: str) -> None:
        self._editing_during_write = (item_id, key, text)

    def unstamp_and_edit_by_hand_during_the_next_write(self, item_id: str, key: str, text: str) -> None:
        self._editing_during_write = (item_id, key, text)
        self._unstamping_during_write = item_id

    def _after_write(self, item_id: str) -> RemoteItem:
        if self._editing_during_write is not None:
            edited_id, key, text = self._editing_during_write
            self._editing_during_write = None
            self.edit_section_by_hand(edited_id, key, text)
            self.items[item_id].revision = self._bump()
        if self._unstamping_during_write is not None:
            self.items[self._unstamping_during_write].stamp = None
            self._unstamping_during_write = None
        self._drop_the_connection_if_asked()
        return self._remote(item_id)

    def _bump(self) -> int:
        self._revision += 1
        return self._revision

    def _new_item_id(self) -> str:
        self._items_made += 1
        return f"page-{self._items_made}"

    def _remote(self, item_id: str) -> RemoteItem:
        item = self.items[item_id]
        content = item.content
        sections = {key: self._in_read_form(text) for key, text in content.sections.items()}
        return RemoteItem(
            item_id,
            content.model_copy(update={"sections": sections}),
            dict(item.raw_sections),
            item.stamp,
            str(item.revision),
            child_ids=item.children,
            set_properties=item.set_properties,
            links=item.links,
        )


@dataclass(frozen=True)
class FakeConnector:
    target_type: type[TargetBase]
    transport: FakeTransport = field(default_factory=FakeTransport)
    limits: tuple[ContentLimit, ...] = ()
    writes: WriteGranularity = "section"
    carries_look: bool = True
    export_target: ExportTarget = "notion"
    writes_look_as_words: bool = False

    def render_regions(self, report: Report, page: LoweredDocument, /) -> tuple[str, ...]:
        return render_notion_regions(page, report.meta.notion_width)

    def section_defaults(
        self, _report: Report, _section: Section, _source_index: int, _target: TargetBase, /
    ) -> SectionDefaults:
        return NO_SECTION_DEFAULTS

    def existing_item_id(self, target: TargetBase, /) -> str | None:
        if isinstance(target, NotionTarget) and target.where.page is not None:
            return notion_page_id(target.where.page)
        return None

    def open_transport(self, _target: TargetBase, /) -> FakeTransport:
        return self.transport


def fake_registry(
    transport: FakeTransport,
    limits: tuple[ContentLimit, ...] = (),
    target_types: tuple[type[TargetBase], ...] = (NotionTarget,),
    writes: WriteGranularity = "section",
    *,
    carries_look: bool = True,
) -> ConnectorRegistry:
    return ConnectorRegistry(
        [
            FakeConnector(target_type, transport, limits, writes, carries_look=carries_look)
            for target_type in target_types
        ]
    )


def notion_and_jira_registry(transport: FakeTransport) -> ConnectorRegistry:
    return fake_registry(transport, target_types=(NotionTarget, JiraTarget))


def publish_to_fakes(
    path: Path,
    transport: FakeTransport,
    *,
    overwrite: bool = False,
    writes: WriteGranularity = "section",
    target_types: tuple[type[TargetBase], ...] = (NotionTarget, JiraTarget),
) -> ApplyOutcome:
    registry = fake_registry(transport, target_types=target_types, writes=writes)
    return apply_publish(prepare_publish(path, registry), overwrite=overwrite)


def document_draft(target: TargetDraft) -> ItemDraft:
    if target.document is None:
        raise AssertionError(f"{target.label} drafts no document item")
    return target.document


def drafted_content(path: Path, section_id: str | None = None) -> ItemContent:
    (target,) = draft_targets(load_authored(path), fake_registry(FakeTransport()))
    return next(item.content for item in target.items if item.section_id == section_id)
