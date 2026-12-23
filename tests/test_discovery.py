from __future__ import annotations

import pytest

from alilnvest_codal import CodalError, Company, FinancialReport, find_annual_report, find_companies, financial_years
from alilnvest_codal import discovery


class _Response:
    def __init__(self, payload):
        self.payload = payload

    def json(self):
        return self.payload


def test_find_companies_ranks_exact_then_prefix_then_name(monkeypatch):
    payloads = {
        discovery.COMPANY_LIST.url: [
            {"sy": "فولاد", "n": "شرکت الف", "st": 3, "t": 1},
            {"sy": "فولاد مبارکه", "n": "شرکت ب", "st": 0, "t": 1, "IG": 1, "RT": 1000000},
            {"sy": "فولاد", "n": "فولاد", "st": 1, "t": 3, "IG": 1, "RT": 1000002},
            {"sy": "فملی", "n": "شرکت فولاد مس", "st": 0, "t": 1},
            {"sy": "مس", "n": "شرکت دیگر", "st": 0, "t": 1},
        ],
        discovery.INDUSTRY_GROUPS.url: [{"Id": 1, "Name": "فلزات اساسی"}],
    }
    calls = []

    def fake_get(url, *, params=None, cache_ttl=None, **kwargs):
        calls.append((url, params, cache_ttl))
        return _Response(payloads[url])

    monkeypatch.setattr(discovery.http, "get", fake_get)
    results = find_companies("فولاد", limit=10)

    assert [company.symbol for company in results] == ["فولاد", "فولاد", "فولاد مبارکه", "فملی"]
    assert all(isinstance(company, Company) for company in results)
    assert results[0].market == "فرابورس ایران"
    assert results[0].company_type == "نهاد مالی یا صندوق"
    assert results[0].industry == "فلزات اساسی"
    assert results[0].reporting_type == "سرمایه‌گذاری"
    assert results[2].market == "بورس تهران"
    assert len(calls) == 2
    assert all(call[2] == discovery.LOOKUP_CACHE_TTL_SECONDS for call in calls)


def test_find_companies_normalizes_persian_arabic_letters_and_spaces(monkeypatch):
    payloads = {
        discovery.COMPANY_LIST.url: [
            {"sy": "کالا", "n": "شرکت کالای ایران"},
        ],
        discovery.INDUSTRY_GROUPS.url: [],
    }
    monkeypatch.setattr(
        discovery.http,
        "get",
        lambda url, **kwargs: _Response(payloads[url]),
    )

    results = find_companies("  كالا  ")
    assert [company.symbol for company in results] == ["کالا"]
    assert find_companies("کالا", limit=1)[0].name == "شرکت کالای ایران"


def test_find_companies_limits_and_validates_query(monkeypatch):
    payloads = {
        discovery.COMPANY_LIST.url: [
            {"sy": "فولاد", "n": "الف", "st": 0},
            {"sy": "فولاد۲", "n": "ب", "st": 0},
        ],
        discovery.INDUSTRY_GROUPS.url: [],
    }
    monkeypatch.setattr(
        discovery.http,
        "get",
        lambda url, **kwargs: _Response(payloads[url]),
    )

    assert len(find_companies("فولاد", limit=1)) == 1
    assert len(find_companies("فولاد", limit=None)) == 2
    for query in ("", "   ", None):
        with pytest.raises(ValueError):
            find_companies(query)
    for limit in (0, -1, 1.5, True):
        with pytest.raises(ValueError):
            find_companies("فولاد", limit=limit)


def test_find_companies_rejects_unexpected_api_payload(monkeypatch):
    monkeypatch.setattr(discovery, "_get_json", lambda endpoint, **kwargs: {"unexpected": []})
    with pytest.raises(CodalError, match="فهرست شرکت‌ها"):
        find_companies("فولاد")


def test_financial_years_normalizes_dates_and_deduplicates(monkeypatch):
    calls = []

    def fake_get(url, *, params=None, cache_ttl=None, **kwargs):
        calls.append((url, params, cache_ttl))
        return _Response(["۱۴۰۵/6/31", "1404-12-29", "1405/06/31", "1405/13/40", None, "invalid"])

    monkeypatch.setattr(discovery.http, "get", fake_get)
    assert financial_years(" فولاد ") == ["1405/06/31", "1404/12/29"]
    assert calls == [(
        discovery.FINANCIAL_YEARS.url,
        {"Symbol": "فولاد"},
        discovery.LOOKUP_CACHE_TTL_SECONDS,
    )]


def test_financial_years_validates_symbol_and_payload(monkeypatch):
    for symbol in ("", "  ", None):
        with pytest.raises(ValueError):
            financial_years(symbol)

    monkeypatch.setattr(discovery, "_get_json", lambda endpoint, **kwargs: {"unexpected": []})
    with pytest.raises(CodalError, match="سال‌های مالی"):
        financial_years("فولاد")


def _annual_report(tracing_no: int, period_end: str, *, consolidated: bool) -> FinancialReport:
    return FinancialReport(
        tracing_no=tracing_no,
        symbol="فولاد",
        company_name="شرکت نمونه",
        title="صورت‌های مالی سالانه",
        sent_date_time="2026-01-01",
        publish_date_time="2026-01-01",
        is_audited=True,
        is_consolidated=consolidated,
        period_end_to_date=period_end,
        year_end_to_date=period_end,
        row_code_df=None,
        raw={},
        statement_kind="income",
    )


def test_find_annual_report_returns_exact_period_and_newest_candidate(monkeypatch):
    reports = [
        _annual_report(111, "1405/12/29", consolidated=False),
        _annual_report(110, "1404/12/29", consolidated=False),
        _annual_report(109, "1404/12/29", consolidated=True),
    ]
    calls = []

    def fake_income_statement(symbol, **kwargs):
        calls.append((symbol, kwargs))
        return reports

    monkeypatch.setattr(discovery, "_income_statement", fake_income_statement)
    result = find_annual_report(" فولاد ", "۱۴۰۴/۱۲/۲۹")

    assert result is reports[1]
    symbol, options = calls[0]
    assert symbol == "فولاد"
    assert options["period_months"] == 12
    assert options["period_end"] == "1404/12/29"
    assert options["max_reports"] == 1
    assert options["include_subsidiaries"] is False
    assert options["consolidated"] is None


def test_find_annual_report_honors_consolidation_and_subsidiary_options(monkeypatch):
    standalone = _annual_report(111, "1404/12/29", consolidated=False)
    consolidated = _annual_report(110, "1404/12/29", consolidated=True)
    calls = []

    def fake_income_statement(symbol, **kwargs):
        calls.append(kwargs)
        return [standalone, consolidated]

    monkeypatch.setattr(discovery, "_income_statement", fake_income_statement)
    result = find_annual_report(
        "فولاد", "1404/12/29", consolidated=True, include_subsidiaries=True,
    )

    assert result is consolidated
    assert calls[0]["consolidated"] is True
    assert calls[0]["include_subsidiaries"] is True


def test_find_annual_report_returns_none_when_not_found(monkeypatch):
    monkeypatch.setattr(discovery, "_income_statement", lambda *args, **kwargs: [])
    assert find_annual_report("فولاد", "1404/12/29") is None


def test_find_annual_report_validates_symbol_and_jalali_date(monkeypatch):
    called = False

    def unexpected_call(*args, **kwargs):
        nonlocal called
        called = True
        return []

    monkeypatch.setattr(discovery, "_income_statement", unexpected_call)
    with pytest.raises(ValueError):
        find_annual_report(" ", "1404/12/29")
    with pytest.raises(ValueError):
        find_annual_report("فولاد", "1404/13/40")
    assert called is False


def test_find_annual_report_filters_period_and_preserves_primary_entity_defaults(monkeypatch):
    from alilnvest_codal import reports

    def letter(tracing_no, title):
        from alilnvest_codal.models import Letter

        return Letter(
            tracing_no=tracing_no, symbol="فولاد", company_name="شرکت نمونه", title=title,
            letter_code="ن-۱۰", sent_date_time="2026-01-01", publish_date_time="2026-01-01",
            has_html=True, has_excel=False, has_pdf=False, has_xbrl=False, has_attachment=False,
            url="https://www.codal.ir/Reports/Decision.aspx", attachment_url=None,
            pdf_url=None, excel_url=None,
        )

    candidates = [
        letter(1, "صورت‌های مالی سال مالی منتهی به 1405/12/29"),
        letter(2, "صورت‌های مالی سال مالی منتهی به 1404/12/29"),
        letter(3, "صورت‌های مالی سال مالی منتهی به 1404/12/29"),
    ]
    requested = {}

    def fake_search(symbol, **kwargs):
        requested.update(kwargs)
        return iter(candidates)

    def fake_datasource(found_letter, **kwargs):
        period = {1: "1405/12/29", 2: "1403/12/29", 3: "1404/12/29"}[found_letter.tracing_no]
        return {
            "periodEndToDate": period,
            "isAudited": True,
            "sheets": [{"aliasName": "IncomeStatement", "title_Fa": "صورت سود و زیان", "tables": []}],
        }

    monkeypatch.setattr(reports, "search_letters", fake_search)
    monkeypatch.setattr(reports, "get_datasource", fake_datasource)
    result = find_annual_report("فولاد", "1404/12/29", consolidated=False, progress=False)

    assert result is not None
    assert result.tracing_no == 3
    assert result.period_end == "1404/12/29"
    assert requested["length"] == 12
    assert requested["consolidated"] is False
    assert requested["childs"] is False
