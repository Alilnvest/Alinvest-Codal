from __future__ import annotations

import pytest

from alilnvest_codal import NewerReportSkippedWarning
from alilnvest_codal import reports
from alilnvest_codal.exceptions import DataSourceError, NetworkError
from alilnvest_codal.models import Letter


def _letter(tracing_no: int, title: str) -> Letter:
    return Letter(
        tracing_no=tracing_no,
        symbol="نماد",
        company_name="شرکت نمونه",
        title=title,
        letter_code="ن-10",
        sent_date_time="2026-01-01",
        publish_date_time="2026-01-01",
        has_html=True,
        has_excel=False,
        has_pdf=False,
        has_xbrl=False,
        has_attachment=False,
        url=f"https://www.codal.ir/Reports/Decision.aspx?TracingNo={tracing_no}",
        attachment_url=None,
        pdf_url=None,
        excel_url=None,
    )


def _datasource() -> dict:
    return {
        "periodEndToDate": "1405/06/31",
        "sheets": [{
            "aliasName": "IncomeStatement",
            "title_Fa": "صورت سود و زیان",
            "tables": [{"cells": [
                {"rowCode": 1, "rowSequence": 1, "columnSequence": 1, "value": "شرح"},
                {"rowCode": 1, "rowSequence": 1, "columnSequence": 2, "value": "مبلغ"},
            ]}],
        }],
    }


@pytest.mark.parametrize(
    ("title", "expected"),
    [
        ("صورت‌های مالی سال مالی منتهی به 1405/06/31", True),
        ("اطلاعات و صورتهای مالی میان‌دوره‌ای", True),
        ("توضیحات در خصوص صورت‌های مالی منتشرشده", False),
        ("توضیحات در خصوص اطلاعات و صورتهای مالی منتشرشده", False),
    ],
)
def test_financial_title_filter_excludes_explanatory_notices(title: str, expected: bool) -> None:
    assert reports.looks_like_financial_report(title) is expected


@pytest.mark.parametrize(
    ("failure", "reason"),
    [(DataSourceError, "no_datasource"), (NetworkError, "network")],
)
@pytest.mark.parametrize("max_concurrency", [1, 2])
def test_newer_skipped_report_emits_structured_warning(
    monkeypatch, failure: type[Exception], reason: str, max_concurrency: int,
) -> None:
    newer = _letter(200, "صورت‌های مالی میان‌دوره‌ای جدید")
    older = _letter(100, "صورت‌های مالی سالانهٔ قبلی")
    oldest = _letter(50, "صورت‌های مالی سالانهٔ قدیمی‌تر")
    monkeypatch.setattr(reports, "search_letters", lambda *args, **kwargs: iter([newer, older, oldest]))

    def get_datasource(letter: Letter, **kwargs):
        if letter.tracing_no == newer.tracing_no:
            if failure is DataSourceError:
                raise failure("temporary failure", tracing_no=letter.tracing_no)
            raise failure("temporary failure")
        return _datasource()

    monkeypatch.setattr(reports, "get_datasource", get_datasource)
    skipped: list[dict] = []

    with pytest.warns(NewerReportSkippedWarning) as recorded:
        result = reports.income_statement(
            "نماد", progress=False, max_concurrency=max_concurrency, skipped=skipped,
        )

    assert [report.tracing_no for report in result] == [older.tracing_no, oldest.tracing_no]
    assert len(recorded) == 1
    warning = recorded[0].message
    assert warning.symbol == "نماد"
    assert warning.returned == 2
    assert warning.skipped[0]["tracing_no"] == newer.tracing_no
    assert warning.skipped[0]["reason"] == reason
    assert skipped[0]["tracing_no"] == newer.tracing_no


def test_explanatory_notice_is_filtered_before_datasource_request(monkeypatch) -> None:
    explanatory = _letter(300, "توضیحات در خصوص صورتهای مالی منتشرشده")
    actual_report = _letter(200, "صورتهای مالی سال مالی منتهی به 1405/06/31")
    monkeypatch.setattr(
        reports, "search_letters", lambda *args, **kwargs: iter([explanatory, actual_report]),
    )
    requested: list[int] = []

    def get_datasource(letter: Letter, **kwargs):
        requested.append(letter.tracing_no)
        return _datasource()

    monkeypatch.setattr(reports, "get_datasource", get_datasource)
    result = reports.income_statement("نماد", max_reports=1, progress=False)

    assert requested == [actual_report.tracing_no]
    assert [report.tracing_no for report in result] == [actual_report.tracing_no]
