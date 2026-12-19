from __future__ import annotations

from alilnvest_codal import reports
from alilnvest_codal.funds import find_fund_sheet, fund_statement
from alilnvest_codal.models import Letter
from alilnvest_codal.sheets import SheetOption


def _letter(tracing_no: int = 10, title: str = "صورت‌های مالی صندوق") -> Letter:
    return Letter(
        tracing_no=tracing_no,
        symbol="آسود",
        company_name="صندوق نمونه",
        title=title,
        letter_code="ن-۱۰",
        sent_date_time="2026-11-01",
        publish_date_time="2026-11-01",
        has_html=True,
        has_excel=True,
        has_pdf=False,
        has_xbrl=False,
        has_attachment=True,
        url="https://www.codal.ir/Reports/Decision.aspx?LetterSerial=sample",
        attachment_url="",
        pdf_url="",
        excel_url="",
    )


def _datasource(alias: str) -> dict:
    return {
        "periodEndToDate": "1405/06/31",
        "yearEndToDate": "1405/12/29",
        "isAudited": False,
        "sheets": [{
            "aliasName": alias,
            "title_Fa": alias,
            "tables": [{"cells": [
                {"rowCode": 1, "rowSequence": 1, "columnSequence": 1, "value": "عنوان"},
                {"rowCode": 1, "rowSequence": 1, "columnSequence": 2, "value": "مقدار"},
            ]}],
        }],
    }


def test_fund_menu_uses_notice_specific_sheet_id_and_alias(monkeypatch):
    letter = _letter()
    monkeypatch.setattr("alilnvest_codal.funds.search_letters", lambda *args, **kwargs: [letter])
    monkeypatch.setattr(
        "alilnvest_codal.funds.list_sheets",
        lambda *args, **kwargs: [
            SheetOption("501", "صورت خالص دارایی‌ها"),
            SheetOption("502", "صورت سود و زیان"),
        ],
    )
    calls = []

    def fake_get_datasource(_letter, *, sheet_id, **kwargs):
        calls.append(sheet_id)
        return _datasource("NetAssets")

    monkeypatch.setattr("alilnvest_codal.funds.get_datasource", fake_get_datasource)
    result = fund_statement("آسود", "net_assets", progress=False)

    assert calls == ["501"]
    assert len(result) == 1
    assert result[0].statement_kind == "net_assets"
    assert result[0].sheet_id == "501"
    assert result[0].sheet_alias == "NetAssets"
    assert result[0].row_code_df.shape == (1, 2)


def test_net_assets_title_matches_persian_arabic_spellings():
    option = SheetOption("15", "صورت خالص دارایی ها")
    assert find_fund_sheet([option], "net_assets") == option


def test_menu_alias_text_is_also_supported():
    option = SheetOption("515", "NetAssets")
    assert find_fund_sheet(iter([option]), "net_assets") == option


def test_net_assets_does_not_match_net_assets_activity():
    activity = SheetOption("16", "صورت گردش خالص دارایی‌ها")
    assert find_fund_sheet([activity], "net_assets") is None
    assert find_fund_sheet([activity], "net_assets_activity") == activity


def test_cash_flow_title_with_intervening_persian_suffix_is_recognized():
    option = SheetOption("902", "صورت جریان های نقدی")
    assert find_fund_sheet([option], "cash_flow") == option


def test_cash_flow_does_not_substitute_net_assets_activity(monkeypatch):
    letter = _letter()
    monkeypatch.setattr("alilnvest_codal.funds.search_letters", lambda *args, **kwargs: [letter])
    monkeypatch.setattr(
        "alilnvest_codal.funds.list_sheets",
        lambda *args, **kwargs: [SheetOption("16", "صورت گردش خالص دارایی‌ها")],
    )

    def should_not_download(*args, **kwargs):
        raise AssertionError("No substitute sheet should be downloaded for cash flow")

    monkeypatch.setattr("alilnvest_codal.funds.get_datasource", should_not_download)
    skipped = []
    result = fund_statement("آسود", "cash_flow", progress=False, skipped=skipped)

    assert result == []
    assert skipped[0]["reason"] == "statement_not_available"
    assert skipped[0]["tracing_no"] == letter.tracing_no


def test_scan_limit_bounds_notices_without_requested_statement(monkeypatch):
    letters = [_letter(n) for n in (10, 9, 8)]
    monkeypatch.setattr("alilnvest_codal.funds.search_letters", lambda *args, **kwargs: letters)
    calls = []

    def list_one_notice(letter, **kwargs):
        calls.append(letter.tracing_no)
        return [SheetOption("15", "صورت خالص دارایی‌ها")]

    monkeypatch.setattr("alilnvest_codal.funds.list_sheets", list_one_notice)
    result = fund_statement("آسود", "cash_flow", max_scan=1, progress=False)

    assert result == []
    assert calls == [10]


def test_dynamic_cash_flow_id_is_selected_and_wrong_alias_is_rejected(monkeypatch):
    letter = _letter()
    monkeypatch.setattr("alilnvest_codal.funds.search_letters", lambda *args, **kwargs: [letter])
    monkeypatch.setattr(
        "alilnvest_codal.funds.list_sheets",
        lambda *args, **kwargs: [SheetOption("873", "صورت جریان وجوه نقد")],
    )
    called_ids = []

    def fake_get_datasource(_letter, *, sheet_id, **kwargs):
        called_ids.append(sheet_id)
        return _datasource("NetWorkingAssets")

    monkeypatch.setattr("alilnvest_codal.funds.get_datasource", fake_get_datasource)
    skipped = []
    result = fund_statement("آسود", "cash_flow", progress=False, skipped=skipped)

    assert called_ids == ["873"]
    assert result == []
    assert skipped[0]["reason"] == "rejected"


def test_company_sheet_ids_and_public_apis_remain_unchanged():
    assert reports.SHEET_ID_BALANCE_SHEET_STANDALONE == "0"
    assert reports.SHEET_ID_BALANCE_SHEET_CONSOLIDATED == "14"
    assert reports.SHEET_ID_CASH_FLOW_STATEMENT_STANDALONE == "9"
    assert reports.SHEET_ID_CASH_FLOW_STATEMENT_CONSOLIDATED == "15"


def test_letter_from_raw_builds_a_letter_and_normalizes_urls():
    letter = Letter.from_raw({
        "TracingNo": 123,
        "Symbol": "آسود",
        "CompanyName": "صندوق نمونه",
        "Title": "صورت‌های مالی",
        "Url": "/Reports/Decision.aspx?x=1",
        "HasHtml": "true",
    })

    assert letter.tracing_no == 123
    assert letter.symbol == "آسود"
    assert letter.url == "https://www.codal.ir/Reports/Decision.aspx?x=1"
    assert letter.has_html is True
