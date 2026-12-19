from __future__ import annotations

import pytest

from alilnvest_codal.exceptions import CodalError
from alilnvest_codal.models import FinancialReport, Letter
from alilnvest_codal.monthly import (
    find_monthly_letter, get_monthly_activity, latest_monthly_letter,
    list_monthly_letters,
)


def _letter(tracing_no: int, title: str) -> Letter:
    return Letter(
        tracing_no=tracing_no, symbol="شپنا", company_name="نمونه", title=title,
        letter_code="ن-۷۱", sent_date_time="2026-01-01", publish_date_time="2026-01-01",
        has_html=True, has_excel=True, has_pdf=False, has_xbrl=False, has_attachment=False,
        url="", attachment_url="", pdf_url="", excel_url="",
    )


def test_list_monthly_letters_filters_jalali_period(monkeypatch):
    rows = [_letter(10, "گزارش فعالیت ماهانه ۱۴۰۵/۰۴"), _letter(20, "گزارش فعالیت ماهانه 1405/05")]
    monkeypatch.setattr("alilnvest_codal.monthly.search_letters", lambda *a, **k: iter(rows))
    result = list_monthly_letters("شپنا", year_month="۱۴۰۵/۰۴")
    assert [row.tracing_no for row in result] == [10]


def test_find_monthly_letter_returns_newest_correction(monkeypatch):
    rows = [_letter(10, "گزارش فعالیت ماهانه 1405/04"), _letter(20, "اصلاحیه گزارش فعالیت ماهانه 1405/04")]
    monkeypatch.setattr("alilnvest_codal.monthly.search_letters", lambda *a, **k: iter(rows))
    assert find_monthly_letter("شپنا", "1405/04").tracing_no == 20


def test_latest_monthly_letter_raises_if_no_notice(monkeypatch):
    monkeypatch.setattr("alilnvest_codal.monthly.search_letters", lambda *a, **k: iter([]))
    with pytest.raises(CodalError, match="گزارش فعالیت ماهانه"):
        latest_monthly_letter("شپنا")


def test_get_monthly_activity_uses_tracing_no_and_groups_tables(monkeypatch):
    letter = _letter(31, "گزارش فعالیت ماهانه دوره 1405/04")
    monkeypatch.setattr("alilnvest_codal.monthly.get_letter", lambda tracing_no: letter)
    monkeypatch.setattr("alilnvest_codal.monthly.get_datasource", lambda *a, **k: {
        "periodEndToDate": "1405/04/31",
        "sheets": [{"title_Fa": "مقدار تولید", "tables": [{"cells": [
            {"rowCode": 1, "rowSequence": 1, "columnSequence": 1, "value": "محصول"},
            {"rowCode": 1, "rowSequence": 1, "columnSequence": 2, "value": "100"},
        ]}]}],
    })
    result = get_monthly_activity("شپنا", tracing_no=31)
    assert result["meta"]["tracing_no"] == 31
    assert len(result["tables"]["production"]) == 1
    assert len(result["all_frames"]) == 1


def test_get_monthly_activity_rejects_wrong_symbol(monkeypatch):
    monkeypatch.setattr("alilnvest_codal.monthly.get_letter", lambda tracing_no: _letter(tracing_no, "گزارش فعالیت ماهانه"))
    with pytest.raises(CodalError, match="متعلق به نماد"):
        get_monthly_activity("فولاد", tracing_no=31)


def test_financial_report_exposes_monthly_compatibility_properties():
    report = FinancialReport(
        tracing_no=31, symbol="لبوتان", company_name="نمونه", title="گزارش ماهانه",
        sent_date_time="2026-01-01", publish_date_time="2026-01-01",
        is_audited=False, is_consolidated=False, period_end_to_date="1405/08/30",
        year_end_to_date="1405/12/29", row_code_df=None,
        raw={"unitNote": "میلیون ریال", "sheets": [{"title_Fa": "فروش", "tables": [{"cells": [
            {"rowCode": 1, "rowSequence": 1, "columnSequence": 1, "value": "محصول"},
            {"rowCode": 1, "rowSequence": 1, "columnSequence": 2, "value": 10},
        ]}]}]},
    )
    assert report.period_end == "1405/08/30"
    assert report.unit_note == "میلیون ریال"
    assert list(report.tables) == ["فروش"]
    assert report.tables["فروش"].shape == (1, 2)
