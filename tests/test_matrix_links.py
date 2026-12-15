import json
import re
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


def test_a_cell_without_an_href_renders_as_it_did() -> None:
    html = _rendered([_matrix(_cell(badge="HAVE", label=LINKED_LABEL))])

    assert "cell-link" not in html.split("<body", 1)[1]


def test_the_stretched_link_covers_the_cell_keeps_label_links_above_it_and_shows_keyboard_focus() -> None:
    html = _rendered([_matrix(_cell(tone="blue", label="x", href="https://example.test"))])

    assert [
        "td.c.linked{position:relative}" in html,
        'a.cell-link::after{content:""; position:absolute; inset:0; border-radius:8px}' in html,
        "td.c a:not(.cell-link){position:relative; z-index:1}" in html,
        "a.cell-link:focus-visible::after{outline:2px solid var(--info-fg); outline-offset:-2px}" in html,
    ] == [True, True, True, True]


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


def test_a_web_href_links_the_bold_badge_name_in_every_export_and_an_anchor_does_not_break_them() -> None:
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


def test_notion_and_slack_write_a_web_href_as_a_link_and_an_anchor_href_as_plain_text() -> None:
    web = _matrix(_cell(tone="red", label="none yet", href="https://example.test/p"))
    jump = _matrix(_cell(tone="red", label="none yet", href="#proof-1"))

    assert [
        "https://example.test/p" in notion_of([web]),
        "https://example.test/p" in slack_of([web]),
        "#proof-1" in notion_of([jump, PROOF_TABLE]),
        "#proof-1" in slack_of([jump, PROOF_TABLE]),
        "none yet" in notion_of([jump, PROOF_TABLE]),
        "none yet" in slack_of([jump, PROOF_TABLE]),
    ] == [True, True, False, False, True, True]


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
    report = parse_report(make_report(blocks=blocks))

    page = render_export(report, "adf").pages["page.adf.json"]

    assert ["https://example.test/p" in page, "#proof-1" in page, "none yet" in page] == [True, False, True]


def test_an_authors_own_same_page_link_in_a_label_is_still_refused_by_notion_jira_and_slack() -> None:
    blocks = [_matrix(_cell(tone="red", label="[the proof](#proof-1)")), PROOF_TABLE]
    report = parse_report(make_report(blocks=blocks))

    for target in ("notion", "adf", "slack"):
        with pytest.raises(ExportRejectedError):
            render_export(report, target)


def _first_data_cell(table: Node) -> ExportRich:
    assert isinstance(table, TableNode)
    return table.rows[0].cells[1].text
