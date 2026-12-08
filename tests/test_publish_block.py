import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
import yaml

from skaldr.cli import main
from skaldr.errors import ReportError
from skaldr.models import parse_report
from skaldr.publish_block import Publish, notion_page_id, without_publish_block
from skaldr.publish_block.source import CANNOT_CUT as CANNOT_CUT_MESSAGE
from skaldr.publish_block.source import _document, _same_documents  # pyright: ignore[reportPrivateUsage]
from skaldr.render import extract_source, render_embed, render_html
from tests.factories import (
    NOTION_PAGE_ID,
    NOTION_PAGE_URL,
    make_jira_target,
    make_notion_target,
    make_publish_report,
    make_report,
    make_section,
    make_slack_target,
)
from tests.factories.auth_factory import site_refusal

OTHER_NOTION_PAGE_ID = "fedcba9876543210fedcba9876543210"
OTHER_NOTION_PAGE_URL = f"https://www.notion.so/Page-Template-{OTHER_NOTION_PAGE_ID}"
PEEK_URL = (
    f"https://www.notion.so/{NOTION_PAGE_ID}?v=00112233445566778899aabbccddeeff&p={OTHER_NOTION_PAGE_ID}&pm=s"
)
SPLIT_ON_INNER: dict[str, Any] = {"doc_id": "plan", "targets": [make_notion_target(split=["inner"])]}
SOURCE_WITH_PUBLISH = f"""\
version: 1
meta:
  title: "Plan"
# notion page for this plan: {NOTION_PAGE_URL}
publish:
  doc_id: plan
  targets:
    - to: notion
      where:
        parent_page: "{NOTION_PAGE_URL}"
# a note on the targets above

blocks:
  - {{ type: text, body: "Hello." }}
"""
SOURCE_WITHOUT_PUBLISH = """\
version: 1
meta:
  title: "Plan"
blocks:
  - { type: text, body: "Hello." }
"""
CANNOT_CUT = "the publish block could not be left out of the page"
DOC_ID_NOT_A_SLUG = "publish.doc_id: String should match pattern '^[a-z0-9]+(?:-[a-z0-9]+)*$'"
NOTION_WHERE_ERROR = "publish.targets.0.notion.where: Value error, "
JIRA_TARGET_ERROR = "publish.targets.0.jira: Value error, "
PUBLISH_ERROR = "publish: Value error, "
SECTION_NAMED_BY_ID = "(a section is named by its `id:`)"
SET_BY_SKALDR = (
    "skaldr sets summary, description, project, issuetype and parent itself, and Jira changes status only "
    "through a transition"
)


def _parse(publish: dict[str, Any]) -> Publish | None:
    return parse_report(make_publish_report(publish)).publish


def _rejects(publish: dict[str, Any], message: str) -> None:
    with pytest.raises(ReportError) as raised:
        _parse(publish)

    assert str(raised.value) == f"invalid content data: {message}"


def test_a_publish_block_reads_every_key_of_each_target() -> None:
    jira = {
        "to": "jira",
        "where": {
            "project": "PLAN",
            "issue_type": "Task",
            "parent": "PLAN-100",
            "site": "example.atlassian.net",
            "fields": {"labels": ["team"]},
        },
        "from": ["st1", "st2"],
        "split": ["st1", "st2"],
        "overrides": {"st2": {"fields": {"priority": "High"}}},
    }
    notion = make_notion_target(split=["st1"])

    publish = _parse({"doc_id": "onboarding-plan", "targets": [notion, jira]})

    assert publish is not None
    assert publish.model_dump(mode="json") == {
        "doc_id": "onboarding-plan",
        "targets": [
            {
                "to": "notion",
                "where": {"parent_page": NOTION_PAGE_URL, "page": None, "workspace": None, "fields": {}},
                "from": None,
                "split": ["st1"],
                "overrides": {},
            },
            {
                "to": "jira",
                "where": {
                    "project": "PLAN",
                    "issue_type": "Task",
                    "parent": "PLAN-100",
                    "site": "https://example.atlassian.net",
                    "fields": {"labels": ["team"]},
                    "fields_from_sections": False,
                },
                "from": ["st1", "st2"],
                "split": ["st1", "st2"],
                "overrides": {"st2": {"fields": {"priority": "High"}}},
            },
        ],
    }


def test_a_report_without_a_publish_block_has_none() -> None:
    assert parse_report(make_report()).publish is None


def test_a_notion_target_may_name_a_workspace_that_is_not_part_of_its_place() -> None:
    in_workspace = make_notion_target(
        where={"parent_page": NOTION_PAGE_URL, "workspace": "Example Workspace"}
    )
    publish = _parse({"doc_id": "plan", "targets": [in_workspace]})

    assert publish is not None
    target = publish.targets[0]
    assert (target.model_dump(mode="json")["where"], target.place_key(), target.place_label()) == (
        {"parent_page": NOTION_PAGE_URL, "page": None, "workspace": "Example Workspace", "fields": {}},
        ("notion", NOTION_PAGE_ID),
        f"notion page {NOTION_PAGE_ID}",
    )


@pytest.mark.parametrize("template", [OTHER_NOTION_PAGE_URL, OTHER_NOTION_PAGE_ID, "none"])
def test_a_parent_page_target_may_name_the_template_its_pages_are_created_from_or_turn_it_off(
    template: str,
) -> None:
    publish = _parse(
        {
            "doc_id": "plan",
            "targets": [make_notion_target(where={"parent_page": NOTION_PAGE_URL, "template": template})],
        }
    )

    assert publish is not None
    target = publish.targets[0]
    assert (target.model_dump(mode="json")["where"], target.place_key()) == (
        {"parent_page": NOTION_PAGE_URL, "page": None, "workspace": None, "fields": {}, "template": template},
        ("notion", NOTION_PAGE_ID),
    )


@pytest.mark.parametrize(
    ("where", "message"),
    [
        pytest.param(
            {"parent_page": NOTION_PAGE_URL, "template": "https://www.notion.so/no-id-here"},
            f"{NOTION_WHERE_ERROR}'https://www.notion.so/no-id-here' is not a Notion page URL "
            "(notion.so, notion.site, notion.com) or a page id, and not `none`",
            id="no-page-id",
        ),
        pytest.param(
            {"parent_page": NOTION_PAGE_URL, "template": "None"},
            f"{NOTION_WHERE_ERROR}'None' is not a Notion page URL (notion.so, notion.site, notion.com) or a "
            "page id, and not `none`",
            id="none-is-lowercase",
        ),
        pytest.param(
            {"page": NOTION_PAGE_URL, "template": OTHER_NOTION_PAGE_ID},
            f"{NOTION_WHERE_ERROR}`template` applies to pages skaldr creates, so it goes with `parent_page`, "
            "not `page`",
            id="with-page",
        ),
        pytest.param(
            {"page": NOTION_PAGE_URL, "template": "none"},
            f"{NOTION_WHERE_ERROR}`template` applies to pages skaldr creates, so it goes with `parent_page`, "
            "not `page`",
            id="none-with-page",
        ),
    ],
)
def test_a_notion_target_refuses_a_template_that_is_not_a_page_or_that_has_no_pages_to_create(
    where: dict[str, Any], message: str
) -> None:
    _rejects({"doc_id": "plan", "targets": [{"to": "notion", "where": where}]}, message)


@pytest.mark.parametrize(
    ("reference", "page_id"),
    [
        pytest.param(NOTION_PAGE_URL, NOTION_PAGE_ID, id="titled-url"),
        pytest.param(f"{NOTION_PAGE_URL}?v=1#h", NOTION_PAGE_ID, id="query-and-fragment"),
        pytest.param(f"{NOTION_PAGE_URL}/", NOTION_PAGE_ID, id="trailing-slash"),
        pytest.param(f"https://notion.so/{NOTION_PAGE_ID}", NOTION_PAGE_ID, id="bare-notion-host"),
        pytest.param(f"https://app.notion.com/p/{NOTION_PAGE_ID}", NOTION_PAGE_ID, id="app-host"),
        pytest.param(f"https://team.notion.site/Page-{NOTION_PAGE_ID}", NOTION_PAGE_ID, id="site-subdomain"),
        pytest.param(NOTION_PAGE_ID.upper(), NOTION_PAGE_ID, id="uppercase-bare-id"),
        pytest.param("01234567-89ab-cdef-0123-456789abcdef", NOTION_PAGE_ID, id="dashed-id"),
        pytest.param(f"Team-Plans-{NOTION_PAGE_ID}", NOTION_PAGE_ID, id="titled-id"),
        pytest.param(f"  {NOTION_PAGE_ID}\n", NOTION_PAGE_ID, id="surrounding-whitespace"),
        pytest.param("a" * 36, None, id="too-long"),
        pytest.param(f"zz{NOTION_PAGE_ID}", None, id="junk-prefix"),
        pytest.param(f"https://example.com/{NOTION_PAGE_ID}", None, id="other-host"),
        pytest.param(f"https://evilnotion.so/{NOTION_PAGE_ID}", None, id="lookalike-host"),
        pytest.param(f"https://www.notion.so.evil.com/{NOTION_PAGE_ID}", None, id="notion-as-a-subdomain"),
        pytest.param(f"ftp://www.notion.so/{NOTION_PAGE_ID}", None, id="non-http-scheme"),
        pytest.param(f"example.com/x-{NOTION_PAGE_ID}", None, id="path-without-scheme"),
        pytest.param("https://www.notion.so/no-id-here", None, id="no-id"),
        pytest.param(PEEK_URL, OTHER_NOTION_PAGE_ID, id="peek-view"),
        pytest.param(
            f"https://www.notion.so/{NOTION_PAGE_ID}?p=fedcba98-7654-3210-fedc-ba9876543210",
            OTHER_NOTION_PAGE_ID,
            id="peek-view-dashed",
        ),
        pytest.param(f"https://www.notion.so/{NOTION_PAGE_ID}?v=1&p=", NOTION_PAGE_ID, id="empty-peek"),
        pytest.param(
            f"https://www.notion.so/{NOTION_PAGE_ID}?p=not-a-page&p={OTHER_NOTION_PAGE_ID}",
            OTHER_NOTION_PAGE_ID,
            id="repeated-peek-last-wins",
        ),
        pytest.param(
            f"https://www.notion.so/{NOTION_PAGE_ID}?p={OTHER_NOTION_PAGE_ID}&p=not-a-page",
            None,
            id="repeated-peek-last-not-an-id",
        ),
        pytest.param(f"https://www.notion.so/{NOTION_PAGE_ID}?v=1&p=not-a-page", None, id="peek-not-an-id"),
        pytest.param(
            f"https://example.com/{NOTION_PAGE_ID}?p={OTHER_NOTION_PAGE_ID}", None, id="peek-off-notion"
        ),
    ],
)
def test_a_notion_page_id_comes_from_a_notion_url_or_a_bare_id(reference: str, page_id: str | None) -> None:
    assert notion_page_id(reference) == page_id


@pytest.mark.parametrize(
    ("where", "message"),
    [
        pytest.param(
            {},
            f"{NOTION_WHERE_ERROR}a notion target names exactly one of `parent_page` or `page`",
            id="neither",
        ),
        pytest.param(
            {"parent_page": NOTION_PAGE_URL, "page": NOTION_PAGE_URL},
            f"{NOTION_WHERE_ERROR}a notion target names exactly one of `parent_page` or `page`",
            id="both",
        ),
        pytest.param(
            {"page": "https://www.notion.so/no-id-here"},
            f"{NOTION_WHERE_ERROR}'https://www.notion.so/no-id-here' is not a Notion page URL "
            "(notion.so, notion.site, notion.com) or a page id",
            id="no-page-id",
        ),
        pytest.param(
            {"parent_page": f"https://www.notion.so/{NOTION_PAGE_ID}?v=1&p=not-a-page&pm=s"},
            f"{NOTION_WHERE_ERROR}'https://www.notion.so/{NOTION_PAGE_ID}?v=1&p=not-a-page&pm=s' shows a "
            "page in peek view, and its `p` value 'not-a-page' is not a Notion page id",
            id="peek-value-not-an-id",
        ),
    ],
)
def test_a_notion_target_names_one_page(where: dict[str, Any], message: str) -> None:
    _rejects({"doc_id": "plan", "targets": [{"to": "notion", "where": where}]}, message)


@pytest.mark.parametrize(
    ("where", "message"),
    [
        pytest.param(
            {"project": "plan", "issue_type": "Task"},
            "publish.targets.0.jira.where.project: String should match pattern '^[A-Z][A-Z0-9_]+$'",
            id="lowercase-project",
        ),
        pytest.param(
            {"project": "PLAN", "issue_type": "Task", "parent": "PLAN-0"},
            "publish.targets.0.jira.where.parent: String should match pattern "
            "'^[A-Z][A-Z0-9_]+-[1-9][0-9]*$'",
            id="parent-numbered-zero",
        ),
        pytest.param(
            {"project": "PLAN", "issue_type": "  "},
            "publish.targets.0.jira.where.issue_type: String should have at least 1 character",
            id="blank-issue-type",
        ),
        pytest.param(
            {"project": "PLAN", "issue_type": "Task", "site": "http://example.atlassian.net"},
            f"publish.targets.0.jira.where.site: Value error, {site_refusal('http://example.atlassian.net')}",
            id="site-not-https",
        ),
    ],
)
def test_a_jira_target_checks_its_keys(where: dict[str, Any], message: str) -> None:
    _rejects({"doc_id": "plan", "targets": [{"to": "jira", "where": where}]}, message)


@pytest.mark.parametrize(
    ("target", "message"),
    [
        pytest.param(
            make_jira_target(where={"project": "PLAN", "issue_type": "Task", "fields": {"summary": "x"}}),
            f"{JIRA_TARGET_ERROR}a jira target cannot set `summary` in `where.fields`; {SET_BY_SKALDR}",
            id="where",
        ),
        pytest.param(
            make_jira_target(
                split=["st1"],
                overrides={
                    "st1": {"fields": {"status": {"name": "Done"}, "description": "x", "labels": ["a"]}}
                },
            ),
            f"{JIRA_TARGET_ERROR}a jira target cannot set `description`, `status` in `overrides.st1.fields`; "
            f"{SET_BY_SKALDR}",
            id="override",
        ),
    ],
)
def test_a_jira_target_leaves_the_fields_skaldr_sets_to_skaldr(target: dict[str, Any], message: str) -> None:
    _rejects({"doc_id": "plan", "targets": [target]}, message)


def test_a_jira_project_key_may_hold_digits_and_underscores() -> None:
    target = make_jira_target(where={"project": "AB_1", "issue_type": "Task", "parent": "AB_1-7"})

    publish = _parse({"doc_id": "plan", "targets": [target]})

    assert publish is not None
    assert publish.model_dump(mode="json")["targets"][0]["where"] == {
        "project": "AB_1",
        "issue_type": "Task",
        "parent": "AB_1-7",
        "site": None,
        "fields": {},
        "fields_from_sections": False,
    }


@pytest.mark.parametrize(
    ("target", "message"),
    [
        pytest.param(
            make_jira_target(removed="archive"),
            "publish.targets.0.jira.removed: Extra inputs are not permitted",
            id="jira-removed-is-not-a-key",
        ),
        pytest.param(
            make_notion_target(removed="archive"),
            "publish.targets.0.notion.removed: Extra inputs are not permitted",
            id="notion-removed-is-not-a-key",
        ),
        pytest.param(
            make_jira_target(on_remote_edit="overwrite"),
            "publish.targets.0.jira.on_remote_edit: Extra inputs are not permitted",
            id="jira-on-remote-edit-is-not-a-key",
        ),
        pytest.param(
            make_notion_target(on_remote_edit="refuse"),
            "publish.targets.0.notion.on_remote_edit: Extra inputs are not permitted",
            id="notion-on-remote-edit-is-not-a-key",
        ),
        pytest.param(
            make_jira_target(from_sections=["st1"]),
            "publish.targets.0.jira.from_sections: Extra inputs are not permitted",
            id="only-the-documented-from-spelling",
        ),
        pytest.param(
            make_jira_target(**{"from": []}),
            "publish.targets.0.jira.from: List should have at least 1 item after validation, not 0",
            id="empty-from",
        ),
        pytest.param(
            {"to": "confluence", "where": {}},
            "publish.targets.0: Input tag 'confluence' found using 'to' does not match any of the expected "
            "tags: 'notion', 'jira', 'slack'",
            id="unknown-service",
        ),
    ],
)
def test_a_target_takes_only_its_documented_keys(target: dict[str, Any], message: str) -> None:
    _rejects({"doc_id": "plan", "targets": [target]}, message)


@pytest.mark.parametrize(
    ("targets", "message"),
    [
        pytest.param(
            [make_notion_target(), make_notion_target(where={"page": NOTION_PAGE_ID})],
            f"{PUBLISH_ERROR}publish targets 1 and 2 both write to notion page {NOTION_PAGE_ID}",
            id="one-notion-page-named-two-ways",
        ),
        pytest.param(
            [
                make_jira_target(),
                make_jira_target(where={"project": "PLAN", "issue_type": "Bug", "fields": {"labels": ["x"]}}),
            ],
            f"{PUBLISH_ERROR}publish targets 1 and 2 both write to jira project PLAN under no parent issue",
            id="one-jira-place-with-other-fields",
        ),
    ],
)
def test_two_targets_cannot_write_to_one_place(targets: list[dict[str, Any]], message: str) -> None:
    _rejects({"doc_id": "plan", "targets": targets}, message)


@pytest.mark.parametrize(
    ("targets", "locations"),
    [
        pytest.param(
            [make_notion_target(), make_notion_target(where={"parent_page": OTHER_NOTION_PAGE_ID})],
            [
                (("notion", NOTION_PAGE_ID), f"notion page {NOTION_PAGE_ID}"),
                (("notion", OTHER_NOTION_PAGE_ID), f"notion page {OTHER_NOTION_PAGE_ID}"),
            ],
            id="two-notion-pages",
        ),
        pytest.param(
            [make_notion_target(), make_notion_target(where={"page": OTHER_NOTION_PAGE_ID})],
            [
                (("notion", NOTION_PAGE_ID), f"notion page {NOTION_PAGE_ID}"),
                (("notion", OTHER_NOTION_PAGE_ID), f"notion page {OTHER_NOTION_PAGE_ID} (written into)"),
            ],
            id="a-notion-parent-page-and-a-page-written-into",
        ),
        pytest.param(
            [make_jira_target(), make_jira_target(where={"project": "OPS", "issue_type": "Task"})],
            [
                (("jira", "PLAN", "", ""), "jira project PLAN under no parent issue"),
                (("jira", "OPS", "", ""), "jira project OPS under no parent issue"),
            ],
            id="two-jira-projects",
        ),
        pytest.param(
            [
                make_jira_target(where={"project": "PLAN", "issue_type": "Task", "parent": "PLAN-1"}),
                make_jira_target(where={"project": "PLAN", "issue_type": "Task", "parent": "PLAN-2"}),
            ],
            [
                (("jira", "PLAN", "PLAN-1", ""), "jira project PLAN under PLAN-1"),
                (("jira", "PLAN", "PLAN-2", ""), "jira project PLAN under PLAN-2"),
            ],
            id="one-jira-project-under-two-parents",
        ),
        pytest.param(
            [
                make_jira_target(
                    where={"project": "PLAN", "issue_type": "Task", "site": "one.atlassian.net"}
                ),
                make_jira_target(
                    where={"project": "PLAN", "issue_type": "Task", "site": "https://two.atlassian.net/jira"}
                ),
                make_jira_target(),
            ],
            [
                (
                    ("jira", "PLAN", "", "https://one.atlassian.net"),
                    "jira project PLAN under no parent issue on https://one.atlassian.net",
                ),
                (
                    ("jira", "PLAN", "", "https://two.atlassian.net"),
                    "jira project PLAN under no parent issue on https://two.atlassian.net",
                ),
                (("jira", "PLAN", "", ""), "jira project PLAN under no parent issue"),
            ],
            id="one-jira-project-on-two-sites-and-on-the-signed-in-one",
        ),
    ],
)
def test_targets_in_different_places_are_accepted_and_each_has_its_own_label(
    targets: list[dict[str, Any]], locations: list[tuple[tuple[str, ...], str]]
) -> None:
    publish = _parse({"doc_id": "plan", "targets": targets})

    assert publish is not None
    assert [(target.place_key(), target.location_label()) for target in publish.targets] == locations
    assert [hasattr(target, "location_key") for target in publish.targets] == [False] * len(targets)


@pytest.mark.parametrize(
    ("target", "message"),
    [
        pytest.param(
            make_notion_target(split=["st1", "nope"]),
            "Value error, publish target 1 (notion) splits on 'nope', which is not the id of a top-level "
            f"section {SECTION_NAMED_BY_ID}",
            id="unknown-split-id",
        ),
        pytest.param(
            make_jira_target(**{"from": ["ghost"]}),
            "Value error, publish target 1 (jira) is built from 'ghost', which is not the id of a top-level "
            f"section {SECTION_NAMED_BY_ID}",
            id="unknown-from-id",
        ),
        pytest.param(
            make_jira_target(**{"from": ["st1", "st1"]}),
            "Value error, publish target 1 (jira) lists 'st1' more than once in `from`",
            id="repeated-from-id",
        ),
        pytest.param(
            make_jira_target(**{"from": ["st1"], "split": ["st2"]}),
            "Value error, publish target 1 (jira) splits on 'st2', which its `from` list leaves out",
            id="split-outside-from",
        ),
        pytest.param(
            make_jira_target(split=["st1"], overrides={"st2": {"fields": {"priority": "High"}}}),
            "Value error, publish target 1 (jira) overrides 'st2', which is not one of its split sections",
            id="override-outside-split",
        ),
        pytest.param(
            make_notion_target(split=["st1", "st1"]),
            "Value error, publish target 1 (notion) lists 'st1' more than once in `split`",
            id="repeated-split-id",
        ),
    ],
)
def test_a_target_names_real_sections_once(target: dict[str, Any], message: str) -> None:
    _rejects({"doc_id": "plan", "targets": [target]}, message)


SECTIONS_ONLY_KEYS: dict[str, Any] = {"from": ["st1", "st2"], "split": ["st1", "st2"], "document_item": False}


@pytest.mark.parametrize(
    ("target", "label"),
    [
        pytest.param(
            make_jira_target(
                where={"project": "PLAN", "issue_type": "Story", "parent": "PLAN-100"}, **SECTIONS_ONLY_KEYS
            ),
            "jira project PLAN under PLAN-100 (sections only)",
            id="jira-under-a-parent-issue",
        ),
        pytest.param(
            make_jira_target(**SECTIONS_ONLY_KEYS),
            "jira project PLAN under no parent issue (sections only)",
            id="jira-at-the-top-of-the-project",
        ),
        pytest.param(
            make_notion_target(**SECTIONS_ONLY_KEYS),
            f"notion page {NOTION_PAGE_ID} (sections only)",
            id="notion",
        ),
    ],
)
def test_a_target_without_a_document_item_publishes_its_split_sections_under_its_own_place(
    target: dict[str, Any], label: str
) -> None:
    sections_only = _parse({"doc_id": "plan", "targets": [target]})
    with_a_document = _parse({"doc_id": "plan", "targets": [{**target, "document_item": True}]})

    assert sections_only is not None
    assert with_a_document is not None
    (published,) = sections_only.targets
    (documented,) = with_a_document.targets
    assert (published.has_document_item, published.location_label(), published.place_key()) == (
        False,
        label,
        documented.place_key(),
    )
    assert published.model_dump(mode="json")["document_item"] is False
    assert "document_item" not in documented.model_dump(mode="json")


@pytest.mark.parametrize(
    ("target", "message"),
    [
        pytest.param(
            make_jira_target(document_item=False),
            "Value error, publish target 1 (jira) has `document_item: false`, so it publishes only its "
            "split sections, and its `split` names none",
            id="no-split",
        ),
        pytest.param(
            make_jira_target(split=["st1"], document_item=False),
            "Value error, publish target 1 (jira) has `document_item: false`, so blocks[0] and section "
            "'st2' (blocks[2]) would have no item to go on; add each section to `split`, or list only the "
            "split sections in `from` to leave the rest out",
            id="a-block-and-a-section-left-over",
        ),
        pytest.param(
            make_notion_target(**{"from": ["st1", "st2"], "split": ["st2"], "document_item": False}),
            "Value error, publish target 1 (notion) has `document_item: false`, so section 'st1' "
            "(blocks[1]) would have no item to go on; add each section to `split`, or list only the split "
            "sections in `from` to leave the rest out",
            id="a-section-from-keeps",
        ),
        pytest.param(
            make_notion_target(where={"page": NOTION_PAGE_ID}, **SECTIONS_ONLY_KEYS),
            "publish.targets.0.notion: Value error, `document_item: false` creates each split section as a "
            "page under `parent_page`; a target that writes into `page` keeps the document on that page, so "
            "it goes with `parent_page`",
            id="notion-page-written-into",
        ),
        pytest.param(
            make_slack_target(**SECTIONS_ONLY_KEYS),
            "publish.targets.0.slack.document_item: Extra inputs are not permitted",
            id="slack",
        ),
    ],
)
def test_a_target_without_a_document_item_leaves_nothing_without_an_item(
    target: dict[str, Any], message: str
) -> None:
    _rejects({"doc_id": "plan", "targets": [target]}, message)


def test_every_block_left_without_an_item_is_named_in_one_list() -> None:
    publish = {"doc_id": "plan", "targets": [make_jira_target(split=["st1"], document_item=False)]}

    with pytest.raises(ReportError) as raised:
        parse_report(make_publish_report(publish, section_ids=("st1", "st2", "st3")))

    assert str(raised.value) == (
        "invalid content data: Value error, publish target 1 (jira) has `document_item: false`, so "
        "blocks[0], section 'st2' (blocks[2]) and section 'st3' (blocks[3]) would have no item to go on; "
        "add each section to `split`, or list only the split sections in `from` to leave the rest out"
    )


def test_every_publish_mistake_is_reported_once_and_together() -> None:
    publish = {
        "doc_id": "plan",
        "targets": [make_notion_target(split=["nope", "nope"]), make_jira_target(**{"from": ["ghost"]})],
    }

    with pytest.raises(ReportError) as raised:
        _parse(publish)

    assert str(raised.value) == (
        "invalid content data: Value error, "
        "publish target 1 (notion) lists 'nope' more than once in `split`; "
        "publish target 1 (notion) splits on 'nope', which is not the id of a top-level section "
        "(a section is named by its `id:`); "
        "publish target 2 (jira) is built from 'ghost', which is not the id of a top-level section "
        "(a section is named by its `id:`)"
    )


def test_a_heading_id_is_not_a_section_a_target_can_split_on() -> None:
    report = make_report(blocks=[{"type": "heading", "text": "Inner", "id": "inner"}], publish=SPLIT_ON_INNER)

    with pytest.raises(
        ReportError, match=re.escape("splits on 'inner', which is not the id of a top-level section")
    ):
        parse_report(report)


def test_a_heading_id_inside_a_section_is_not_a_section_a_target_can_split_on() -> None:
    report = make_report(
        blocks=[make_section("outer", blocks=[{"type": "heading", "text": "Inner", "id": "inner"}])],
        publish=SPLIT_ON_INNER,
    )

    with pytest.raises(ReportError) as raised:
        parse_report(report)

    assert str(raised.value) == (
        "invalid content data: Value error, publish target 1 (notion) splits on 'inner', which is not "
        "the id of a top-level section (a section is named by its `id:`)"
    )


def test_a_section_id_used_twice_cannot_name_a_publish_item() -> None:
    report = make_report(
        blocks=[make_section("inner"), make_section("inner", title="Other")], publish=SPLIT_ON_INNER
    )

    with pytest.raises(ReportError) as raised:
        parse_report(report)

    assert str(raised.value) == (
        "invalid content data: Value error, heading/section id(s) used more than once: ['inner'], at "
        "blocks.0.section.id, blocks.1.section.id; heading and section ids must be unique"
    )


@pytest.mark.parametrize(
    ("doc_id", "message"),
    [
        pytest.param("p", "publish.doc_id: String should have at least 2 characters", id="one-character"),
        pytest.param("Plan", DOC_ID_NOT_A_SLUG, id="uppercase"),
        pytest.param("-plan", DOC_ID_NOT_A_SLUG, id="leading-hyphen"),
        pytest.param("plan-", DOC_ID_NOT_A_SLUG, id="trailing-hyphen"),
        pytest.param("a--b", DOC_ID_NOT_A_SLUG, id="double-hyphen"),
        pytest.param("plan doc", DOC_ID_NOT_A_SLUG, id="space"),
    ],
)
def test_a_doc_id_is_a_slug_of_at_least_two_characters(doc_id: str, message: str) -> None:
    _rejects({"doc_id": doc_id, "targets": [make_notion_target()]}, message)


def test_a_publish_block_with_no_targets_retires_the_document() -> None:
    publish = _parse({"doc_id": "plan", "targets": []})

    assert publish is not None
    assert publish.model_dump(mode="json") == {"doc_id": "plan", "targets": []}


def test_a_publish_block_still_needs_its_targets_key() -> None:
    _rejects({"doc_id": "plan"}, "publish.targets: Field required")


def test_the_publish_block_its_leading_comments_and_every_line_up_to_the_next_key_are_left_out() -> None:
    assert without_publish_block(SOURCE_WITH_PUBLISH) == SOURCE_WITHOUT_PUBLISH


@pytest.mark.parametrize(
    ("source", "embedded"),
    [
        pytest.param('a: 1\n"publish":\n  doc_id: x\nb: 2\n', "a: 1\nb: 2\n", id="quoted-key"),
        pytest.param('a: 1\n"\\x70ublish":\n  doc_id: x\nb: 2\n', "a: 1\nb: 2\n", id="hex-escaped-key"),
        pytest.param('a: 1\n"\\u0070ublish":\n  doc_id: x\nb: 2\n', "a: 1\nb: 2\n", id="unicode-escaped-key"),
        pytest.param("a: 1\npublish :\n  doc_id: x\nb: 2\n", "a: 1\nb: 2\n", id="space-before-colon"),
        pytest.param(
            "publish: {a: 1}\nversion: 1\npublish: {b: 2}\n", "version: 1\n", id="key-written-twice"
        ),
        pytest.param("\ufeffpublish:\n  doc_id: x\nb: 2\n", "b: 2\n", id="byte-order-mark"),
        pytest.param("a: 1\npublish:\n  doc_id: x\n", "a: 1\n", id="publish-last"),
        pytest.param("a: 1\npublish: !include p.yaml\nb: 2\n", "a: 1\nb: 2\n", id="include"),
        pytest.param("a: 1\r\npublish:\r\n  doc_id: x\r\nb: 2\r\n", "a: 1\r\nb: 2\r\n", id="crlf"),
        pytest.param(
            "a: 1\npublish: {doc_id: a,\ntargets: []}\nb: 2\n",
            "a: 1\nb: 2\n",
            id="flow-mapping-over-two-lines",
        ),
        pytest.param(
            "defaults: &d [a]\npublish:\n  x: *d\nb: 2\n",
            "defaults: &d [a]\nb: 2\n",
            id="alias-to-an-outside-anchor",
        ),
        pytest.param(
            "base: &b\n  k: 1\npublish: *b\nc: 2\n", "base: &b\n  k: 1\nc: 2\n", id="publish-is-an-alias"
        ),
        pytest.param("publish: &p [*p]\nb: 1\n", "b: 1\n", id="self-referencing-anchor-inside"),
    ],
)
def test_every_spelling_of_a_top_level_publish_key_is_left_out(source: str, embedded: str) -> None:
    assert without_publish_block(source) == embedded


@pytest.mark.parametrize(
    "source",
    [
        pytest.param('version: 1\nmeta: { title: "x" }\nblocks: []\n', id="no-publish-key"),
        pytest.param("a: 1\npublisher: me\n", id="a-key-that-only-starts-with-publish"),
        pytest.param("a:\n  publish: nested\n", id="a-nested-publish-key"),
        pytest.param("- publish\n- b\n", id="a-list-document"),
    ],
)
def test_a_source_without_a_top_level_publish_key_is_embedded_unchanged(source: str) -> None:
    assert without_publish_block(source) == source


@pytest.mark.parametrize(
    "source",
    [
        pytest.param("<<: {publish: {doc_id: secret-doc}}\nb: 2\n", id="merged-in-mapping"),
        pytest.param("<<: [{publish: {doc_id: secret-doc}}]\nb: 2\n", id="merged-in-list"),
        pytest.param("publish: &p\n  a: 1\nother: *p\n", id="anchor-inside-used-outside"),
        pytest.param(
            "<<: {publish: {a: 1}}\npublish: {a: 1}\nb: 2\n", id="merged-publish-equal-to-the-written-one"
        ),
        pytest.param("{publish: {a: 1}, b: 2}\n", id="one-line-flow-document"),
        pytest.param("{a: 1, publish: {b: 2}}\n", id="flow-document-ending-in-publish"),
        pytest.param("{publish: {a: 1},\nb: 2}\n", id="flow-document-over-two-lines"),
        pytest.param("a: 1\n?\n  publish\n:\n  d: X\nb: 1\n", id="explicit-key"),
    ],
)
def test_a_publish_block_that_cannot_be_cut_out_exactly_stops_the_render(source: str) -> None:
    with pytest.raises(ReportError, match=re.escape(CANNOT_CUT)):
        without_publish_block(source)


@pytest.mark.parametrize(
    ("source", "embedded"),
    [
        pytest.param(
            "notes: |\n  run:\n    make\n  # done\npublish:\n  id: x\nb: 1\n",
            "notes: |\n  run:\n    make\n  # done\nb: 1\n",
            id="a-hash-line-closing-the-previous-block-scalar-stays",
        ),
        pytest.param(
            "title: t\n\n# ids for sync: PLAN-7\n\npublish:\n  id: x\n",
            "title: t\n",
            id="a-comment-a-blank-line-above-the-block-goes-with-it",
        ),
        pytest.param(
            "title: t\n# kept\nx: 1\n\n# ids: PLAN-7\npublish:\n  id: x\nb: 2\n",
            "title: t\n# kept\nx: 1\nb: 2\n",
            id="a-comment-above-another-key-stays",
        ),
        pytest.param("a: .nan\npublish: {x: 1}\n", "a: .nan\n", id="a-not-a-number-value-elsewhere"),
    ],
)
def test_the_comments_left_out_are_the_ones_next_to_the_block(source: str, embedded: str) -> None:
    assert without_publish_block(source) == embedded


@pytest.mark.parametrize(
    ("source", "embedded"),
    [
        pytest.param(
            "a: -0.0\nb: 0.0\npublish: {doc_id: x}\n",
            "a: -0.0\nb: 0.0\n",
            id="negative-zero-beside-zero",
        ),
        pytest.param(
            "a: &s [1]\nb: *s\npublish: {doc_id: x}\n",
            "a: &s [1]\nb: *s\n",
            id="one-list-shared-by-an-alias",
        ),
        pytest.param(
            "a: [1]\nb: [1]\npublish: {doc_id: x}\n",
            "a: [1]\nb: [1]\n",
            id="two-equal-lists-written-twice",
        ),
    ],
)
def test_values_outside_the_publish_block_are_embedded_as_written_whatever_their_equality(
    source: str, embedded: str
) -> None:
    assert without_publish_block(source) == embedded


@pytest.mark.timeout(5)
def test_shared_aliases_are_compared_once_so_an_alias_bomb_stays_fast() -> None:
    levels = ["l0: &l0 [x, x, x, x, x, x, x, x, x]"]
    levels += [f"l{depth}: &l{depth} [" + ", ".join([f"*l{depth - 1}"] * 9) + "]" for depth in range(1, 13)]
    source = "\n".join([*levels, "publish: {id: x}"]) + "\n"

    assert without_publish_block(source) == "\n".join(levels) + "\n"


def test_a_source_that_does_not_parse_stops_the_render_naming_why() -> None:
    with pytest.raises(
        ReportError, match=re.escape("the source could not be read to leave its publish block out")
    ):
        without_publish_block("publish: [\n")


def test_a_rendered_page_carries_its_source_without_the_publish_block() -> None:
    html = render_html(parse_report(yaml.safe_load(SOURCE_WITH_PUBLISH)), source=SOURCE_WITH_PUBLISH)

    assert (extract_source(html), NOTION_PAGE_ID in html) == (SOURCE_WITHOUT_PUBLISH, False)


def test_an_embedded_fragment_carries_its_source_without_the_publish_block() -> None:
    html = render_embed(parse_report(yaml.safe_load(SOURCE_WITH_PUBLISH)), source=SOURCE_WITH_PUBLISH)

    assert (extract_source(html), NOTION_PAGE_ID in html) == (SOURCE_WITHOUT_PUBLISH, False)


@pytest.mark.parametrize("renderer", [render_html, render_embed])
def test_a_source_holding_only_a_publish_block_stops_the_render(
    renderer: Callable[..., str],
) -> None:
    with pytest.raises(ReportError) as raised:
        renderer(parse_report(make_report()), source="publish:\n  doc_id: plan\n")

    assert str(raised.value) == CANNOT_CUT_MESSAGE


def test_a_render_stops_rather_than_embed_a_block_it_cannot_cut() -> None:
    source = (
        "<<: {publish: {doc_id: secret-doc}}\nversion: 1\nmeta: {title: T}\nblocks: [{type: text, body: x}]\n"
    )

    with pytest.raises(ReportError, match=re.escape(CANNOT_CUT)):
        render_html(parse_report(make_report()), source=source)


def test_the_cli_writes_a_page_without_the_publish_block(tmp_path: Path) -> None:
    data_path = tmp_path / "doc.yaml"
    data_path.write_text(SOURCE_WITH_PUBLISH, encoding="utf-8")

    assert main([str(data_path), "-o", str(tmp_path / "page.html")]) == 0

    assert extract_source((tmp_path / "page.html").read_text(encoding="utf-8")) == SOURCE_WITHOUT_PUBLISH


def test_check_fails_on_a_split_id_that_names_no_section(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    path = tmp_path / "doc.yaml"
    path.write_text(
        yaml.safe_dump(
            make_publish_report({"doc_id": "plan", "targets": [make_notion_target(split=["st9"])]})
        ),
        encoding="utf-8",
    )

    assert main(["--check", str(path)]) == 1

    assert "splits on 'st9', which is not the id of a top-level section" in capsys.readouterr().err


@pytest.mark.parametrize(
    ("left", "right"),
    [
        pytest.param("a: 1\nb: [x, {c: 2}]\n", "a: 1\nb: [x, {c: 2}]\n", id="same-nested-document"),
        pytest.param("a: 1\nb: 2\n", "b: 2\na: 1\n", id="key-order-is-not-compared"),
        pytest.param("a: 1\n1: b\n", "a: 1\n1: b\n", id="mixed-key-types"),
        pytest.param("a: 'x'\n", "a: x\n", id="quoted-and-unquoted-scalar"),
        pytest.param("a: .nan\n", "a: .nan\n", id="not-a-number-equals-itself"),
        pytest.param("a: !include p.yaml\n", "a: !include p.yaml\n", id="include-tag"),
        pytest.param("a: &x [1]\nb: *x\n", "a: &y [1]\nb: *y\n", id="shared-alias"),
        pytest.param("a: &p [*p]\n", "a: &q [*q]\n", id="alias-cycle"),
        pytest.param("a: !!set {x, y}\n", "a: !!set {y, x}\n", id="set-order-is-not-compared"),
        pytest.param("a: 2026-01-01\n", "a: 2026-01-01\n", id="same-date"),
    ],
)
def test_two_sources_with_the_same_values_compare_equal(left: str, right: str) -> None:
    assert _same_documents(_document(left), _document(right))


@pytest.mark.parametrize(
    ("left", "right"),
    [
        pytest.param("a: 1\n", "a: 2\n", id="different-value"),
        pytest.param("a: 1\n", "b: 1\n", id="different-key"),
        pytest.param("a: 1\n", "a: 1\nb: 2\n", id="extra-key"),
        pytest.param("a: 1\n", "a: 1.0\n", id="int-and-float"),
        pytest.param("a: 1\n", "a: true\n", id="int-and-bool"),
        pytest.param("a: 1\n", "a: '1'\n", id="int-and-string"),
        pytest.param("a: true\n", "a: 'true'\n", id="bool-and-string"),
        pytest.param("a: ~\n", "a: ''\n", id="null-and-empty-string"),
        pytest.param("a: [1, 2]\n", "a: [2, 1]\n", id="list-order-is-compared"),
        pytest.param("a: [1, [2, 3]]\n", "a: [1, [2, 4]]\n", id="nested-list-element"),
        pytest.param("a: [1]\n", "a: [1, 1]\n", id="list-length"),
        pytest.param("a: [1]\n", "a: {0: 1}\n", id="list-and-mapping"),
        pytest.param("a: !include p.yaml\n", "a: [p.yaml]\n", id="include-and-plain-list"),
        pytest.param("a: !include p.yaml\n", "a: !include q.yaml\n", id="include-of-another-file"),
        pytest.param("a: .nan\n", "a: 1.0\n", id="not-a-number-and-number"),
        pytest.param(
            "a: !include p.yaml\n", "a: ['!include', p.yaml]\n", id="include-and-a-list-of-its-parts"
        ),
        pytest.param("a: !!set {x}\n", "a: !!set {y}\n", id="different-set"),
        pytest.param("a: 2026-01-01\n", "a: 2026-01-01 00:00:00\n", id="date-and-timestamp"),
    ],
)
def test_two_sources_with_different_values_compare_unequal(left: str, right: str) -> None:
    assert not _same_documents(_document(left), _document(right))


def test_a_jira_site_is_read_the_way_skaldr_auth_reads_it() -> None:
    where = {"project": "PLAN", "issue_type": "Task", "site": " Example.atlassian.net/jira "}

    publish = _parse({"doc_id": "plan", "targets": [make_jira_target(where=where)]})

    assert publish is not None
    assert publish.model_dump(mode="json", exclude_none=True)["targets"][0]["where"] == {
        "project": "PLAN",
        "issue_type": "Task",
        "site": "https://example.atlassian.net",
        "fields": {},
        "fields_from_sections": False,
    }
