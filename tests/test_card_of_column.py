import re
from typing import Any

import pytest

from skaldr.compute import DerivedCardTally, derived_card_tally, matrix_tallies, table_tallies
from skaldr.errors import ReportError
from skaldr.export import render_export
from skaldr.export_targets import EXPORT_TARGETS, ExportTarget
from skaldr.models import Cards, Report, parse_report
from skaldr.render import render_html
from tests.factories import make_report

DIMENSION_BADGES: dict[str, Any] = {
    "GAP": {"label": "Gap", "tone": "red", "legend": "missing"},
    "HAVE": {"label": "Have", "tone": "green", "legend": "covered"},
}
ROWS = [f"row {number}" for number in range(1, 18)]
COLUMNS = ["Docs", "Tests", "Alerts"]


def _matrix_of_17_rows_and_3_columns(gaps_in_docs: int = 7) -> dict[str, Any]:
    cells: list[dict[str, Any]] = [
        {"row": row, "col": "Docs", "badge": "GAP" if index < gaps_in_docs else "HAVE"}
        for index, row in enumerate(ROWS)
    ]
    cells += [{"row": row, "col": "Tests", "badge": "HAVE"} for row in ROWS]
    return {"type": "matrix", "id": "baseline", "rows": ROWS, "columns": COLUMNS, "cells": cells}


def _cards(*items: dict[str, Any]) -> dict[str, Any]:
    return {"type": "cards", "items": list(items)}


def _report(*items: dict[str, Any]) -> Report:
    return parse_report(
        make_report(blocks=[_cards(*items), _matrix_of_17_rows_and_3_columns()], badges=DIMENSION_BADGES)
    )


def _tallies_of(report: Report) -> list[DerivedCardTally]:
    cards = report.blocks[0]
    assert isinstance(cards, Cards)
    matrices, tables = matrix_tallies(report), table_tallies(report)
    return [derived_card_tally(card, matrices, tables) for card in cards.items]


def test_a_card_with_of_column_counts_the_badge_in_that_column_and_divides_by_its_rows() -> None:
    report = _report(
        {"badge": "GAP", "of_matrix": "baseline", "of_column": "Docs"},
        {"badge": "GAP", "of_matrix": "baseline"},
        {"badge": "HAVE", "of_matrix": "baseline", "of_column": "Alerts"},
    )

    assert _tallies_of(report) == [
        DerivedCardTally(counted=7, total=17),
        DerivedCardTally(counted=7, total=51),
        DerivedCardTally(counted=0, total=17),
    ]


def test_html_shows_the_column_share_and_leaves_a_card_without_of_column_on_the_whole_grid() -> None:
    html = render_html(
        _report(
            {"badge": "GAP", "of_matrix": "baseline", "of_column": "Docs"},
            {"badge": "GAP", "of_matrix": "baseline"},
        )
    )

    assert '<div class="n">7 <span class="pct">of 17 · 41.2%</span></div>' in html
    assert '<div class="n">7 <span class="pct">of 51 · 13.7%</span></div>' in html


@pytest.mark.parametrize("target", EXPORT_TARGETS)
def test_every_export_shows_the_column_share(target: ExportTarget) -> None:
    blocks = [
        _cards({"badge": "GAP", "of_matrix": "baseline", "of_column": "Docs"}),
        _matrix_of_17_rows_and_3_columns(),
    ]
    report = parse_report(make_report(blocks=blocks, badges=DIMENSION_BADGES))

    page = "".join(render_export(report, target).pages.values())

    assert "7 of 17 (41.2%)" in page


def test_of_column_without_of_matrix_is_refused() -> None:
    card = {"badge": "GAP", "of_column": "Docs"}

    with pytest.raises(ReportError, match=re.escape("`of_column` narrows an `of_matrix` count")):
        parse_report(make_report(blocks=[_cards(card)], badges=DIMENSION_BADGES))


def test_of_column_on_a_card_that_counts_tables_is_refused() -> None:
    card = {"badge": "GAP", "of_tables": ["t"], "of_column": "Docs"}

    with pytest.raises(ReportError, match=re.escape("`of_column` narrows an `of_matrix` count")):
        parse_report(make_report(blocks=[_cards(card)], badges=DIMENSION_BADGES))


def test_of_column_naming_a_column_the_matrix_lacks_is_refused_with_the_path_and_the_columns() -> None:
    card = {"badge": "GAP", "of_matrix": "baseline", "of_column": "Docz"}

    with pytest.raises(ReportError) as raised:
        parse_report(
            make_report(blocks=[_cards(card), _matrix_of_17_rows_and_3_columns()], badges=DIMENSION_BADGES)
        )

    assert (
        "card of_column names 'Docz', which is not a column of matrix 'baseline' "
        "(its columns: ['Docs', 'Tests', 'Alerts']), at blocks.0.cards.items.0.of_column"
    ) in str(raised.value)


def test_a_blank_of_column_is_refused() -> None:
    card = {"badge": "GAP", "of_matrix": "baseline", "of_column": "  "}

    with pytest.raises(
        ReportError, match=re.escape("blocks.0.cards.items.0.of_column: String should match pattern '\\S'")
    ):
        parse_report(
            make_report(blocks=[_cards(card), _matrix_of_17_rows_and_3_columns()], badges=DIMENSION_BADGES)
        )
