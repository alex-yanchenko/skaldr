import re
from pathlib import Path
from typing import Any

import pytest
from pydantic import JsonValue

from skaldr.errors import ConnectorError, PublishError
from skaldr.publish import ConnectorRegistry
from skaldr.publish.drafts import draft_targets
from skaldr.publish.engine import Applied, ItemStatus, apply_publish, prepare_publish, publish_status
from skaldr.publish.jira import JiraConnector
from skaldr.publish.links import paired_items
from skaldr.publish.notion.connector import NotionConnector
from skaldr.publish.plan import ItemRef, describe_plan
from skaldr.publish.state import load_state, state_path_for
from skaldr.publish.transport import ShownLink
from skaldr.publish_block import JiraTarget, NotionTarget
from skaldr.services import Service
from tests.factories.auth_factory import make_jira_credentials, make_notion_credentials, seed_notion
from tests.factories.jira_factory import DONE, TO_DO, FakeJira
from tests.factories.notion_factory import InMemoryNotion, numbered_id
from tests.factories.publish_factory import (
    DOC_ID,
    FAKE_ITEM_ADDRESS,
    REFUSED_WRITE,
    TARGET_LABEL,
    FakeTransport,
    authored_garden,
    drafted_content,
    fake_registry,
    make_garden_blocks,
    make_notion_publish,
    publish_to_fakes,
    write_garden_report,
)
from tests.factories.report_factory import (
    NOTION_PAGE_ID,
    NOTION_PAGE_URL,
    make_jira_target,
    make_notion_target,
)

SECTIONS_LABEL = f"{TARGET_LABEL} (sections only)"
TOOLS = ItemRef(SECTIONS_LABEL, "tools")
PLANTING = ItemRef(SECTIONS_LABEL, "planting")
STORIES_LABEL = "jira project DEMO under DEMO-100 (sections only)"
GARDEN_SECTIONS = ["tools", "planting"]
WATERING: dict[str, Any] = {
    "type": "section",
    "id": "watering",
    "title": "Watering",
    "collapsed": False,
    "blocks": [{"type": "text", "body": "Water at dawn."}],
}


def _sections_only(sections: list[str] = GARDEN_SECTIONS, **target: Any) -> dict[str, Any]:
    return make_notion_publish(**{"from": sections, "split": sections, "document_item": False, **target})


def _published_then_rewritten(tmp_path: Path, transport: FakeTransport, **rewritten: Any) -> Path:
    path = write_garden_report(tmp_path, publish=_sections_only())
    publish_to_fakes(path, transport)
    write_garden_report(tmp_path, **{"publish": _sections_only(), **rewritten})
    transport.forget_calls()
    return path


def test_a_first_publish_creates_each_section_under_the_targets_place_and_no_document_item(
    tmp_path: Path,
) -> None:
    path = write_garden_report(tmp_path, publish=_sections_only())
    transport = FakeTransport()
    planned = describe_plan(prepare_publish(path, fake_registry(transport)).plan)

    outcome = publish_to_fakes(path, transport)
    target = load_state(state_path_for(path), DOC_ID).targets[SECTIONS_LABEL]

    assert planned == [
        f"{SECTIONS_LABEL}: 2 to create, 0 to update, 0 to archive",
        '  create   section tools "Tools"',
        '  create   section planting "Planting"',
    ]
    assert (outcome, transport.writes(), target.document, list(target.sections)) == (
        Applied(('create   section tools "Tools"', 'create   section planting "Planting"')),
        [("create", "Tools", "", ""), ("create", "Planting", "", "")],
        None,
        GARDEN_SECTIONS,
    )
    assert [transport.items[item_id].content for item_id in ("page-1", "page-2")] == [
        drafted_content(path, "tools"),
        drafted_content(path, "planting"),
    ]


def test_each_section_item_takes_the_targets_fields_under_its_own_overrides(tmp_path: Path) -> None:
    publish = _sections_only(
        where={"parent_page": NOTION_PAGE_URL, "fields": {"Area": "Shed"}},
        overrides={"tools": {"fields": {"Area": "Tool wall"}}},
    )
    path = write_garden_report(tmp_path, publish=publish)
    transport = FakeTransport()

    publish_to_fakes(path, transport)

    assert [transport.items[item_id].fields for item_id in ("page-1", "page-2")] == [
        {"Area": "Tool wall"},
        {"Area": "Shed"},
    ]


def test_a_renamed_section_updates_the_title_of_its_own_item(tmp_path: Path) -> None:
    transport = FakeTransport()
    renamed = make_garden_blocks(tools_title="Garden tools")
    path = _published_then_rewritten(tmp_path, transport, blocks=renamed)

    outcome = publish_to_fakes(path, transport)

    assert (outcome, transport.items["page-1"].title, transport.items["page-2"].title) == (
        Applied(("update   section tools: title", "update   section tools: tools (blocks[1])")),
        "Garden tools",
        "Planting",
    )


def test_a_section_removed_from_the_document_archives_its_item_and_leaves_the_rest(tmp_path: Path) -> None:
    transport = FakeTransport()
    without_planting = [block for block in make_garden_blocks() if block.get("id") != "planting"]
    path = _published_then_rewritten(
        tmp_path, transport, publish=_sections_only(["tools"]), blocks=without_planting
    )

    outcome = publish_to_fakes(path, transport)
    target = load_state(state_path_for(path), DOC_ID).targets[SECTIONS_LABEL]

    assert (outcome, transport.writes(), transport.items["page-2"].archived, list(target.sections)) == (
        Applied(("archive  section planting (page-2)",)),
        [("archive", "page-2")],
        True,
        ["tools"],
    )


def test_a_publish_that_stopped_between_two_creates_creates_only_the_rest(tmp_path: Path) -> None:
    path = write_garden_report(tmp_path, publish=_sections_only())
    transport = FakeTransport()
    transport.fail_on_write(2)

    with pytest.raises(ConnectorError, match=f"^{REFUSED_WRITE}$"):
        publish_to_fakes(path, transport)
    transport.forget_calls()
    transport.stop_failing()
    second_try = publish_to_fakes(path, transport)

    assert (second_try, transport.writes()) == (
        Applied(('create   section planting "Planting"',)),
        [("create", "Planting", "", "")],
    )


def test_the_status_names_each_section_item_and_no_document_item(tmp_path: Path) -> None:
    transport = FakeTransport()
    path = _published_then_rewritten(tmp_path, transport, blocks=make_garden_blocks(planting="Sow in May."))

    assert publish_status(prepare_publish(path, fake_registry(transport))) == (
        ItemStatus(TOOLS, "page-1", ("in sync",)),
        ItemStatus(PLANTING, "page-2", ("changed in the YAML",)),
    )


@pytest.mark.parametrize(
    ("before", "after", "moved"),
    [
        pytest.param(
            make_notion_publish(split=GARDEN_SECTIONS),
            _sections_only(),
            f"moved from {TARGET_LABEL} to {SECTIONS_LABEL};",
            id="dropping-the-document-item",
        ),
        pytest.param(
            _sections_only(),
            make_notion_publish(split=GARDEN_SECTIONS),
            f"moved from {SECTIONS_LABEL} to {TARGET_LABEL};",
            id="adding-a-document-item",
        ),
    ],
)
def test_turning_the_document_item_on_or_off_after_a_publish_is_a_move(
    tmp_path: Path, before: dict[str, Any], after: dict[str, Any], moved: str
) -> None:
    transport = FakeTransport()
    path = write_garden_report(tmp_path, publish=before)
    publish_to_fakes(path, transport)
    write_garden_report(tmp_path, publish=after)
    transport.forget_calls()

    with pytest.raises(PublishError, match=re.escape(f"the Notion target {moved}")):
        publish_to_fakes(path, transport)
    assert transport.writes() == []


def test_a_section_item_pairs_only_with_the_same_section_in_the_other_service() -> None:
    publish = {
        "doc_id": DOC_ID,
        "targets": [
            make_notion_target(split=["tools"]),
            make_jira_target(
                where={"project": "DEMO", "issue_type": "Story", "parent": "DEMO-100"},
                **{"from": GARDEN_SECTIONS, "split": GARDEN_SECTIONS, "document_item": False},
            ),
        ],
    }
    registry = fake_registry(FakeTransport(), target_types=(NotionTarget, JiraTarget))

    pairs = paired_items(draft_targets(authored_garden(publish=publish), registry))

    assert pairs == {
        ItemRef(TARGET_LABEL, None): (),
        ItemRef(TARGET_LABEL, "tools"): (ItemRef(STORIES_LABEL, "tools"),),
        ItemRef(STORIES_LABEL, "tools"): (ItemRef(TARGET_LABEL, "tools"),),
        ItemRef(STORIES_LABEL, "planting"): (),
    }


def test_each_section_page_is_created_directly_under_the_parent_page(tmp_path: Path) -> None:
    seed_notion(make_notion_credentials())
    notion = InMemoryNotion()
    notion.add_page(NOTION_PAGE_URL, "Team plans")
    registry = ConnectorRegistry([NotionConnector(http=notion.mock(), sleep=lambda _: None)])
    path = write_garden_report(tmp_path, publish=_sections_only())

    outcome = apply_publish(prepare_publish(path, registry))

    tools, planting = (numbered_id(made).replace("-", "") for made in (1, 2))
    assert (outcome, notion.markdown_of(NOTION_PAGE_ID).splitlines()) == (
        Applied(('create   section tools "Tools"', 'create   section planting "Planting"')),
        [
            f'<page url="https://www.notion.so/{tools}">Tools</page>',
            f'<page url="https://www.notion.so/{planting}">Planting</page>',
        ],
    )


def _stories(sections: list[str], parent: str | None = "DEMO-100") -> dict[str, Any]:
    where = {"project": "DEMO", "issue_type": "Story", **({} if parent is None else {"parent": parent})}
    return {
        "doc_id": DOC_ID,
        "targets": [
            make_jira_target(where=where, **{"from": sections, "split": sections, "document_item": False})
        ],
    }


def _jira_registry(jira: FakeJira) -> ConnectorRegistry:
    return ConnectorRegistry(
        [
            JiraConnector(
                sign_in=lambda _site: make_jira_credentials(),
                http_transport=jira.transport(),
                sleep=jira.sleeps.append,
            )
        ]
    )


def _placed(jira: FakeJira, key: str) -> dict[str, JsonValue]:
    fields = jira.issues[key].fields
    return {name: fields[name] for name in ("summary", "issuetype", "parent", "status")}


def _story(summary: str, status: JsonValue) -> dict[str, JsonValue]:
    return {
        "summary": summary,
        "issuetype": {"name": "Story"},
        "parent": {"key": "DEMO-100"},
        "status": status,
    }


def test_three_sections_land_as_sibling_stories_under_the_parent_then_follow_a_rename_and_a_removal(
    tmp_path: Path,
) -> None:
    jira = FakeJira()
    with_watering = [*GARDEN_SECTIONS, "watering"]
    path = write_garden_report(
        tmp_path, publish=_stories(with_watering), blocks=[*make_garden_blocks(), WATERING]
    )

    first = apply_publish(prepare_publish(path, _jira_registry(jira)))
    created = {key: _placed(jira, key) for key in jira.issues}
    write_garden_report(
        tmp_path, publish=_stories(GARDEN_SECTIONS), blocks=make_garden_blocks(tools_title="Garden tools")
    )
    second = apply_publish(prepare_publish(path, _jira_registry(jira)))

    assert (first, created) == (
        Applied(
            (
                'create   section tools "Tools"',
                'create   section planting "Planting"',
                'create   section watering "Watering"',
            )
        ),
        {
            "DEMO-1": _story("Tools", TO_DO),
            "DEMO-2": _story("Planting", TO_DO),
            "DEMO-3": _story("Watering", TO_DO),
        },
    )
    assert (second, {key: _placed(jira, key) for key in jira.issues}) == (
        Applied(
            (
                "update   section tools: title",
                "update   section tools: tools (blocks[1])",
                "archive  section watering (DEMO-3)",
            )
        ),
        {
            "DEMO-1": _story("Garden tools", TO_DO),
            "DEMO-2": _story("Planting", TO_DO),
            "DEMO-3": _story("Watering", DONE),
        },
    )


def test_a_target_naming_no_parent_creates_each_section_issue_at_the_top_of_the_project(
    tmp_path: Path,
) -> None:
    jira = FakeJira()
    path = write_garden_report(tmp_path, publish=_stories(GARDEN_SECTIONS, parent=None))

    apply_publish(prepare_publish(path, _jira_registry(jira)))

    placed = {key: (issue.fields["summary"], "parent" in issue.fields) for key, issue in jira.issues.items()}
    assert placed == {"DEMO-1": ("Tools", False), "DEMO-2": ("Planting", False)}


def test_each_section_becomes_a_row_of_the_database_the_parent_page_names(tmp_path: Path) -> None:
    seed_notion(make_notion_credentials())
    notion = InMemoryNotion()
    notion.add_database(NOTION_PAGE_ID)
    registry = ConnectorRegistry([NotionConnector(http=notion.mock(), sleep=lambda _: None)])
    publish = _sections_only(
        where={"parent_page": NOTION_PAGE_URL, "fields": {"Area": "Shed"}},
        overrides={"tools": {"fields": {"Area": "Tool wall"}}},
    )
    path = write_garden_report(tmp_path, publish=publish)

    apply_publish(prepare_publish(path, registry))

    assert {page.title: page.properties["Area"] for page in notion.pages.values()} == {
        "Tools": ("rich_text", "Tool wall"),
        "Planting": ("rich_text", "Shed"),
    }


def _linked(item_id: str, service: Service, title: str) -> ShownLink:
    return ShownLink(service=service, item_id=item_id, url=f"{FAKE_ITEM_ADDRESS}{item_id}", title=title)


def test_a_section_issue_and_the_same_sections_page_link_to_each_other_and_nothing_else(
    tmp_path: Path,
) -> None:
    publish = {
        "doc_id": DOC_ID,
        "targets": [
            make_notion_target(split=["tools"]),
            make_jira_target(
                where={"project": "DEMO", "issue_type": "Story", "parent": "DEMO-100"},
                **{"from": GARDEN_SECTIONS, "split": GARDEN_SECTIONS, "document_item": False},
            ),
        ],
    }
    path = write_garden_report(tmp_path, publish=publish)
    transport = FakeTransport()

    publish_to_fakes(path, transport)

    assert {item_id: item.links for item_id, item in transport.items.items()} == {
        "page-1": (),
        "page-2": (_linked("page-3", "jira", "Tools"),),
        "page-3": (_linked("page-2", "notion", "Tools"),),
        "page-4": (),
    }
