from __future__ import annotations

import pytest

from alilnvest_codal import NewerReportSkippedWarning, reports
from alilnvest_codal.exceptions import DataSourceError
from alilnvest_codal.models import Letter


def _letter(tracing_no: int = 123) -> Letter:
    return Letter(
        tracing_no=tracing_no, symbol="نماد", company_name="شرکت نمونه", title="صورت‌های مالی",
        letter_code="ن-۱۰", sent_date_time="2026-01-01", publish_date_time="2026-01-01",
        has_html=True, has_excel=True, has_pdf=False, has_xbrl=False, has_attachment=False,
        url=f"https://www.codal.ir/Reports/Decision.aspx?LetterSerial={tracing_no}",
        attachment_url="", pdf_url="", excel_url="",
    )


def _datasource(alias: str) -> dict:
    return {
        "periodEndToDate": "1405/06/31",
        "sheets": [{"aliasName": alias, "title_Fa": alias, "tables": [{"cells": [
            {"rowCode": 1, "rowSequence": 1, "columnSequence": 1, "value": "شرح"},
            {"rowCode": 1, "rowSequence": 1, "columnSequence": 2, "value": "مقدار"},
        ]}]}],
    }


@pytest.mark.parametrize(
    ("function", "alias", "expected"),
    [
        (reports.income_statement, "IncomeStatement", "income"),
        (reports.balance_sheet, "BalanceSheet", "balance"),
        (reports.cash_flow_statement, "CashFlow", "cashflow"),
        (reports.equity_changes_statement, "ChangesInPropertyRights", "equity"),
        (reports.comprehensive_income_statement, "ComprehensiveIncomeStatement", "comprehensive"),
    ],
)
def test_statement_kind_never_none(monkeypatch, function, alias, expected):
    monkeypatch.setattr("alilnvest_codal.reports.search_letters", lambda *a, **k: iter([_letter()]))
    monkeypatch.setattr("alilnvest_codal.reports.get_datasource", lambda *a, **k: _datasource(alias))

    result = function("نماد", max_reports=1, progress=False)

    assert len(result) == 1
    assert result[0].statement_kind == expected


def test_cashflow_rejects_balance_sheet(monkeypatch):
    letter = _letter()
    monkeypatch.setattr("alilnvest_codal.reports.search_letters", lambda *a, **k: iter([letter]))
    monkeypatch.setattr("alilnvest_codal.reports.get_datasource", lambda *a, **k: _datasource("BalanceSheet"))

    with pytest.raises(DataSourceError, match="انتظار cashflow بود، اما balance برگشت"):
        reports.cash_flow_statement("نماد", max_reports=1, progress=False)


def test_wrong_sheet_is_skipped_and_later_valid_report_is_returned(monkeypatch):
    letters = [_letter(123), _letter(124)]
    monkeypatch.setattr("alilnvest_codal.reports.search_letters", lambda *a, **k: iter(letters))
    monkeypatch.setattr(
        "alilnvest_codal.reports.get_datasource",
        lambda letter, **kwargs: _datasource("BalanceSheet" if letter.tracing_no == 123 else "CashFlow"),
    )

    with pytest.warns(NewerReportSkippedWarning):
        result = reports.cash_flow_statement("نماد", max_reports=1, progress=False)

    assert [report.tracing_no for report in result] == [124]
    assert result[0].statement_kind == "cashflow"
