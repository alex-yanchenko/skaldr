import json
import re
from collections.abc import Callable, Mapping
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import pytest

from skaldr.cli import main
from skaldr.errors import ExportRejectedError, ReportError
from skaldr.export import render_export
from skaldr.export.inline import bold, plain
from skaldr.export.runs import ExportRich, SectionLink
from skaldr.export.tree import Node, TableNode
from skaldr.export_targets import EXPORT_TARGETS, ExportTarget
from skaldr.models import Matrix, MatrixCell, parse_report
from skaldr.render import render_html
from skaldr.richtext import Link, Plain
from tests.factories import (
    HAVE_BADGE,
    lowered,
    make_report,
    markdown_of,
    notion_of,
    parsed_block,
    slack_of,
)

PROOF_TABLE: dict[str, Any] = {
    "type": "table",
    "columns": [{"key": "a", "label": "Evidence"}],
    "rows": [{"a": "the proof", "anchor": "proof-1"}],
}
LINKED_LABEL = "[runbook](https://example.test/runbook)"


def _matrix(*cells: dict[str, Any]) -> dict[str, Any]:
    return {"type": "matrix", "rows": ["r"], "columns": ["c1", "c2"], "cells": list(cells)}


def _cell(**fields: Any) -> dict[str, Any]:
    return {"row": "r", "col": "c1", **fields}


def _rendered(blocks: list[dict[str, Any]]) -> str:
    return render_html(parse_report(make_report(blocks=blocks, badges=HAVE_BADGE)))


class _AnchorNesting(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.open_anchors = 0
        self.deepest = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:  # noqa: ARG002
        if tag == "a":
            self.open_anchors += 1
            self.deepest = max(self.deepest, self.open_anchors)

    def handle_endtag(self, tag: str) -> None:
        if tag == "a":
            self.open_anchors -= 1


def _deepest_anchor_nesting(html: str) -> int:
    parser = _AnchorNesting()
    parser.feed(html)
    return parser.deepest


@pytest.mark.parametrize(
    "href",
    [
        pytest.param("https://example.test/proof", id="https-url"),
        pytest.param("http://example.test/proof#part", id="http-url-with-a-fragment"),
        pytest.param("#proof-1", id="same-page-anchor"),
    ],
)
def test_a_matrix_cell_takes_a_web_url_or_a_same_page_anchor_as_its_href(href: str) -> None:
    matrix = parsed_block(Matrix, _matrix(_cell(tone="blue", label="x", href=href)))

    assert matrix.cells[0] == MatrixCell(row="r", col="c1", tone="blue", label="x", href=href)


@pytest.mark.parametrize(
    ("href", "message"),
    [
        pytest.param(
            "ftp://example.test", "matrix cell `href` must be an http:// or https:// link", id="ftp"
        ),
        pytest.param("mailto:a@example.test", "must be an http:// or https:// link", id="mailto"),
        pytest.param("relative/path", "must be an http:// or https:// link", id="relative"),
        pytest.param("https://exa mple.test", "is not a valid URL (it holds whitespace)", id="whitespace"),
        pytest.param("#", "or a `#anchor` on this page", id="empty-anchor"),
        pytest.param("#two words", "or a `#anchor` on this page", id="anchor-with-a-space"),
    ],
)
def test_a_matrix_cell_href_that_is_neither_a_web_url_nor_an_anchor_is_refused(
    href: str, message: str
) -> None:
    report = make_report(blocks=[_matrix(_cell(tone="blue", label="x", href=href))])

    with pytest.raises(ReportError, match=re.escape(message)):
        parse_report(report)


def test_an_href_on_a_cell_that_shows_no_text_is_refused_naming_the_cell() -> None:
    report = make_report(blocks=[_matrix(_cell(tone="green", href="https://example.test"))])

    with pytest.raises(ReportError) as raised:
        parse_report(report)

    assert (
        "matrix cell ('r', 'c1') has an `href` but shows no text, so there is nothing to click; "
        "add a `label` or a `badge`"
    ) in str(raised.value)


def test_a_cell_with_a_badge_a_label_link_and_an_href_to_a_row_renders_both_as_links_without_nesting() -> (
    None
):
    html = _rendered([_matrix(_cell(badge="HAVE", label=LINKED_LABEL, href="#proof-1")), PROOF_TABLE])

    assert (
        '<td class="c green linked"><span>'
        '<a class="cell-link" href="#proof-1"><span class="chip">Have</span></a> '
        '<a href="https://example.test/runbook">runbook</a></span></td>'
    ) in html
    assert '<tr id="proof-1" class="row">' in html
    assert _deepest_anchor_nesting(html) == 1


def test_a_cell_without_a_chip_links_its_text() -> None:
    html = _rendered([_matrix(_cell(badge="HAVE", href="https://example.test/proof"))])

    assert (
        '<td class="c green linked"><span><a class="cell-link" href="https://example.test/proof">Have</a>'
        "</span></td>"
    ) in html


def test_a_cell_link_url_is_escaped_in_the_attribute() -> None:
    html = _rendered([_matrix(_cell(tone="blue", label="x", href='https://example.test/?a=1&b="2"'))])

    assert 'href="https://example.test/?a=1&amp;b=&#34;2&#34;"' in html


def test_a_cell_without_an_href_has_no_cell_link() -> None:
    html = _rendered([_matrix(_cell(badge="HAVE", label=LINKED_LABEL))])

    assert "cell-link" not in html.split("<body", 1)[1]


@pytest.mark.parametrize(
    "rule",
    [
        pytest.param("td.c.linked{position:relative}", id="the-cell-is-the-positioning-parent"),
        pytest.param(
            'a.cell-link::after{content:""; position:absolute; inset:0; border-radius:8px}',
            id="the-link-stretches-over-the-cell",
        ),
        pytest.param(
            "td.c a:not(.cell-link){position:relative; z-index:1}", id="label-links-sit-above-the-stretch"
        ),
        pytest.param(
            "a.cell-link:focus-visible::after{outline:2px solid var(--info-fg); outline-offset:-2px}",
            id="keyboard-focus-is-outlined-on-the-cell",
        ),
        pytest.param(
            "td.c a.cell-link .chip{text-decoration:underline; text-underline-offset:2px}",
            id="a-linked-chip-is-underlined-as-an-inline-block-does-not-inherit-it",
        ),
    ],
)
def test_the_stylesheet_carries_the_stretched_link_rule(rule: str) -> None:
    html = _rendered([_matrix(_cell(tone="blue", label="x", href="https://example.test"))])

    assert rule in html


def test_the_stylesheet_does_not_strip_the_underline_from_a_linked_cell_text() -> None:
    html = _rendered([_matrix(_cell(tone="blue", label="x", href="https://example.test"))])

    assert "td.c a.cell-link{text-decoration:none}" not in html


def test_a_cell_that_links_its_text_while_the_text_holds_a_link_is_refused() -> None:
    blocks = [
        _matrix(_cell(badge="HAVE", label="[Have](https://example.test/a)", href="#proof-1")),
        PROOF_TABLE,
    ]

    with pytest.raises(ReportError) as raised:
        _rendered(blocks)

    assert str(raised.value) == (
        "blocks.0.matrix.cells.0.href: matrix cell ('r', 'c1') links its text with `href`, but that text "
        "holds a link of its own and links cannot nest; remove the link from the `label`, give the "
        "`badge` a name that differs from the label so the badge name carries the link, or drop the `href`"
    )


def test_a_toned_cell_that_links_its_text_while_the_text_holds_a_link_is_refused() -> None:
    blocks = [_matrix(_cell(tone="blue", label="[x](https://example.test/a)", href="https://example.test/b"))]

    with pytest.raises(ReportError, match="links cannot nest"):
        _rendered(blocks)


def test_a_cell_whose_badge_name_carries_the_href_may_keep_a_link_in_its_label() -> None:
    html = _rendered([_matrix(_cell(badge="HAVE", label=LINKED_LABEL, href="https://example.test/b"))])

    assert _deepest_anchor_nesting(html) == 1


def test_an_href_on_a_badge_whose_name_is_blank_and_has_no_label_is_refused_as_showing_no_text() -> None:
    badges = {"BLANK": {"label": "", "tone": "red", "legend": False}}
    blocks = [_matrix(_cell(badge="BLANK", href="https://example.test"))]

    with pytest.raises(ReportError, match=re.escape("has an `href` but shows no text")):
        render_html(parse_report(make_report(blocks=blocks, badges=badges)))


def test_an_href_to_a_heading_slug_is_a_valid_anchor() -> None:
    html = _rendered(
        [{"type": "heading", "text": "Evidence"}, _matrix(_cell(tone="blue", label="x", href="#evidence"))]
    )

    assert 'href="#evidence"' in html


def test_an_href_to_an_anchor_nothing_on_the_page_has_fails_the_render_naming_the_cell() -> None:
    blocks = [_matrix(_cell(tone="blue", label="x", href="#missing")), PROOF_TABLE]

    with pytest.raises(ReportError) as raised:
        _rendered(blocks)

    assert str(raised.value) == (
        "blocks.0.matrix.cells.0.href: matrix cell ('r', 'c1') links to unknown anchor '#missing': "
        "no heading, section or table row has that id"
    )


def test_check_fails_on_an_href_that_names_a_missing_anchor(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    content = tmp_path / "page.yaml"
    content.write_text(
        json.dumps(make_report(blocks=[_matrix(_cell(tone="blue", label="x", href="#missing"))])),
        encoding="utf-8",
    )

    exit_code = main(["--check", str(content)])

    assert exit_code == 1
    assert "matrix cell ('r', 'c1') links to unknown anchor '#missing'" in capsys.readouterr().err


def test_markdown_links_the_bold_badge_name_for_a_web_href_and_keeps_a_working_link_for_an_anchor() -> None:
    web = _matrix(_cell(badge="HAVE", label=LINKED_LABEL, href="https://example.test/proof"))
    jump = _matrix(_cell(badge="HAVE", label="runbook", href="#proof-1"))

    assert [markdown_of([web], badges=HAVE_BADGE), markdown_of([jump, PROOF_TABLE], badges=HAVE_BADGE)] == [
        "|  | c1 | c2 |\n| --- | --- | --- |\n"
        "| **r** | 🟢 [**Have**](https://example.test/proof) · "
        "[runbook](https://example.test/runbook) |  |\n",
        "|  | c1 | c2 |\n| --- | --- | --- |\n"
        "| **r** | 🟢 [**Have**](#proof-1) · runbook |  |\n\n"
        "| Evidence |\n| --- |\n"
        '| <a id="proof-1"></a>the proof |\n',
    ]


def test_a_web_href_links_the_text_when_no_chip_is_shown() -> None:
    page = markdown_of([_matrix(_cell(tone="red", label="none yet", href="https://example.test/p"))])

    assert "| **r** | 🔴 [none yet](https://example.test/p) |  |" in page


@pytest.mark.parametrize(
    "written_by", [pytest.param(notion_of, id="notion"), pytest.param(slack_of, id="slack")]
)
def test_notion_and_slack_write_a_web_href_as_a_link(
    written_by: Callable[[list[dict[str, Any]]], str],
) -> None:
    web = _matrix(_cell(tone="red", label="none yet", href="https://example.test/p"))

    assert "https://example.test/p" in written_by([web])


@pytest.mark.parametrize(
    "written_by", [pytest.param(notion_of, id="notion"), pytest.param(slack_of, id="slack")]
)
def test_notion_and_slack_write_an_anchor_href_as_plain_text(
    written_by: Callable[[list[dict[str, Any]]], str],
) -> None:
    jump = _matrix(_cell(tone="red", label="none yet", href="#proof-1"))

    page = written_by([jump, PROOF_TABLE])

    assert "#proof-1" not in page
    assert "none yet" in page


def test_lowering_wraps_the_state_in_a_link_run_for_a_web_href_and_a_section_link_run_for_an_anchor() -> None:
    web = _matrix(_cell(badge="HAVE", href="https://example.test/p"))
    jump = _matrix(_cell(badge="HAVE", label="runbook", href="#proof-1"))

    web_table = lowered([web], badges=HAVE_BADGE)[0]
    jump_table = lowered([jump, PROOF_TABLE], badges=HAVE_BADGE)[0]

    assert [_first_data_cell(web_table), _first_data_cell(jump_table)] == [
        (Link(plain("Have"), "https://example.test/p"),),
        (SectionLink(bold("Have"), "proof-1"), Plain(" · "), Plain("runbook")),
    ]


def test_jira_exports_an_anchor_href_without_the_link_and_a_web_href_with_it() -> None:
    blocks = [
        _matrix(
            _cell(tone="red", label="none yet", href="#proof-1"),
            {"row": "r", "col": "c2", "tone": "red", "label": "other", "href": "https://example.test/p"},
        ),
        PROOF_TABLE,
    ]

    page = _pages_of(blocks, "adf")["page.adf.json"]

    assert "https://example.test/p" in page
    assert "#proof-1" not in page
    assert "none yet" in page


@pytest.mark.parametrize("target", ["notion", "adf", "slack"])
def test_an_authors_own_same_page_link_in_a_label_is_still_refused(target: ExportTarget) -> None:
    blocks = [_matrix(_cell(tone="red", label="[the proof](#proof-1)")), PROOF_TABLE]

    with pytest.raises(ExportRejectedError):
        _pages_of(blocks, target)


@pytest.mark.parametrize("target", EXPORT_TARGETS)
def test_an_export_refuses_an_href_to_a_missing_anchor_naming_the_cell(target: ExportTarget) -> None:
    blocks = [_matrix(_cell(tone="blue", label="x", href="#missing")), PROOF_TABLE]

    with pytest.raises(
        ReportError, match=re.escape("matrix cell ('r', 'c1') links to unknown anchor '#missing'")
    ):
        _pages_of(blocks, target)


@pytest.mark.parametrize("target", EXPORT_TARGETS)
def test_an_export_refuses_an_href_on_a_text_that_holds_a_link(target: ExportTarget) -> None:
    link_in_label = _cell(badge="HAVE", label="[Have](https://example.test/a)", href="https://example.test/b")

    with pytest.raises(ReportError, match="links cannot nest"):
        _pages_of([_matrix(link_in_label)], target, badges=HAVE_BADGE)


@pytest.mark.parametrize("target", ["notion", "adf", "slack"])
def test_an_anchored_row_is_written_exactly_as_the_same_row_without_the_anchor(target: ExportTarget) -> None:
    unanchored = {**PROOF_TABLE, "rows": [{"a": "the proof"}]}

    assert _pages_of([PROOF_TABLE], target) == _pages_of([unanchored], target)


def test_a_cell_in_one_section_links_to_a_row_in_another_section() -> None:
    cell_section = {
        "type": "section",
        "title": "Verdicts",
        "blocks": [_matrix(_cell(tone="blue", label="x", href="#proof-1"))],
    }
    row_section = {"type": "section", "title": "Evidence", "blocks": [PROOF_TABLE]}

    html = _rendered([cell_section, row_section])

    assert '<a class="cell-link" href="#proof-1">x</a>' in html
    assert '<tr id="proof-1" class="row">' in html


def test_a_label_holding_an_angle_bracket_and_an_ampersand_is_escaped_once() -> None:
    html = _rendered([_matrix(_cell(tone="blue", label="a < b & c"))])

    assert "<span>a &lt; b &amp; c</span>" in html


def test_a_row_anchor_equal_to_a_heading_slug_is_written_under_another_id_that_every_link_reaches() -> None:
    blocks = [
        {"type": "heading", "text": "Evidence", "id": "evidence-heading"},
        {"type": "text", "body": "Jump to [the heading](#evidence-heading) or [the row](#evidence)."},
        _matrix(_cell(tone="blue", label="x", href="#evidence")),
        {**PROOF_TABLE, "rows": [{"a": "the proof", "anchor": "evidence"}]},
    ]

    page = markdown_of(blocks)

    assert page == (
        "## Evidence\n\n"
        "Jump to [the heading](#evidence) or [the row](#evidence-1).\n\n"
        "|  | c1 | c2 |\n| --- | --- | --- |\n"
        "| **r** | 🔵 [x](#evidence-1) |  |\n\n"
        "| Evidence |\n| --- |\n"
        '| <a id="evidence-1"></a>the proof |\n'
    )


def _pages_of(blocks: list[dict[str, Any]], target: ExportTarget, **overrides: Any) -> Mapping[str, str]:
    return render_export(parse_report(make_report(blocks=blocks, **overrides)), target).pages


def _first_data_cell(table: Node) -> ExportRich:
    assert isinstance(table, TableNode)
    return table.rows[0].cells[1].text
