"""Company discovery and fiscal-year lookups on Codal's search API."""

from __future__ import annotations

import re
from typing import Any

from . import http
from .endpoints import COMPANY_LIST, FINANCIAL_YEARS, INDUSTRY_GROUPS
from .exceptions import CodalError, NetworkError
from .models import Company, FinancialReport
from .progress import ProgressCallback
from .search import _SEARCH_HEADERS
from .reports import income_statement as _income_statement
from .utils import normalize_fa, validate_jdate

LOOKUP_CACHE_TTL_SECONDS = 12 * 60 * 60
_ASCII_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "0123456789" * 2)

_MARKETS = {
    0: "بورس تهران",
    1: "فرابورس ایران",
    2: "ثبت‌شده، پذیرفته‌نشده",
    3: "ثبت‌نشده نزد سازمان",
    4: "بورس کالای ایران",
    5: "بورس انرژی ایران",
}
_COMPANY_TYPES = {
    1: "ناشر",
    2: "کارگزار",
    3: "نهاد مالی یا صندوق",
    4: "نهاد عمومی",
    5: "شرکت دولتی",
}
_REPORTING_TYPES = {
    1_000_000: "تولیدی",
    1_000_001: "پیمانکاری",
    1_000_002: "سرمایه‌گذاری",
    1_000_003: "بانک",
    1_000_004: "لیزینگ",
    1_000_005: "خدماتی",
    1_000_006: "بیمه",
    1_000_007: "حمل‌ونقل دریایی",
    1_000_008: "کشاورزی",
    1_000_009: "تأمین سرمایه",
}
_LISTED_MARKET_CODES = frozenset({0, 1, 4, 5})


def _get_json(endpoint: Any, *, params: dict[str, Any] | None = None) -> Any:
    """Fetch cached JSON through the library's shared HTTP layer."""
    response = http.get(
        endpoint.url,
        params=params,
        # بدون Accept: application/json سرور کدال پاسخ غیر JSON برمی‌گرداند.
        headers=_SEARCH_HEADERS,
        cache_ttl=LOOKUP_CACHE_TTL_SECONDS,
    )
    try:
        payload = response.json()
        if isinstance(payload, list):
            return payload
        http.discard_cached(endpoint.url, params, _SEARCH_HEADERS)
        return payload
    except (TypeError, ValueError) as exc:
        http.discard_cached(endpoint.url, params, _SEARCH_HEADERS)
        raise CodalError(f"پاسخ JSON معتبر از کدال دریافت نشد ({endpoint.url}): {exc}") from exc


def _field_int(row: dict[str, Any], key: str) -> int | None:
    value = row.get(key)
    if value is None or value == "":
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _industry_names() -> dict[int, str]:
    payload = _get_json(INDUSTRY_GROUPS)
    if not isinstance(payload, list):
        raise CodalError("ساختار فهرست گروه‌های صنعت کدال غیرمنتظره بود.")
    result: dict[int, str] = {}
    for item in payload:
        if not isinstance(item, dict):
            continue
        try:
            industry_id = int(item["Id"])
        except (KeyError, TypeError, ValueError):
            continue
        name = item.get("Name")
        if name:
            result[industry_id] = str(name).strip()
    return result


def find_companies(query: str, *, limit: int | None = 10) -> list[Company]:
    """Find Codal companies by exact/prefix/partial symbol or company name.

    Results are ranked with exact matches first, then symbol prefixes, name
    matches, and partial symbol matches. Listed entities sort ahead of other
    entities within the same match rank. ``limit=None`` returns every match.
    Company and industry reference data are cached by the shared HTTP layer.
    """
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query باید نام یا نماد غیرخالی باشد")
    if limit is not None and (not isinstance(limit, int) or isinstance(limit, bool) or limit < 1):
        raise ValueError("limit باید عدد صحیح مثبت یا None باشد")

    needle = normalize_fa(query)
    if not needle.strip("\u200c\u200d\u200e\u200f"):
        raise ValueError("query باید نام یا نماد غیرخالی باشد")
    companies = _get_json(COMPANY_LIST)
    if not isinstance(companies, list):
        raise CodalError("ساختار فهرست شرکت‌های کدال غیرمنتظره بود.")
    industries = _industry_names()

    ranked: list[tuple[tuple[Any, ...], Company]] = []
    for row in companies:
        if not isinstance(row, dict):
            continue
        symbol = str(row.get("sy") or "").strip()
        name = str(row.get("n") or "").strip()
        symbol_key, name_key = normalize_fa(symbol), normalize_fa(name)
        if not symbol_key and not name_key:
            continue

        if needle in (symbol_key, name_key):
            match_rank = 0
        elif symbol_key.startswith(needle):
            match_rank = 1
        elif needle in name_key:
            match_rank = 2
        elif needle in symbol_key:
            match_rank = 3
        else:
            continue

        market_code = _field_int(row, "st")
        company_type_code = _field_int(row, "t")
        reporting_type_code = _field_int(row, "RT")
        industry_code = _field_int(row, "IG")
        company = Company(
            symbol=symbol,
            name=name,
            market=_MARKETS.get(market_code),
            company_type=_COMPANY_TYPES.get(company_type_code),
            industry=industries.get(industry_code) if industry_code is not None else None,
            reporting_type=_REPORTING_TYPES.get(reporting_type_code),
            market_code=market_code,
            company_type_code=company_type_code,
            industry_code=industry_code,
            reporting_type_code=reporting_type_code,
            raw=row,
        )
        is_not_listed = market_code not in _LISTED_MARKET_CODES
        ranked.append(((match_rank, is_not_listed, len(symbol_key), name_key), company))

    ranked.sort(key=lambda item: item[0])
    matches = [company for _, company in ranked]
    return matches if limit is None else matches[:limit]


def financial_years(symbol: str) -> list[str]:
    """Return Codal's known Jalali fiscal year-end dates for an exact symbol."""
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValueError("symbol باید نماد غیرخالی باشد")
    payload = _get_json(FINANCIAL_YEARS, params={"Symbol": symbol.strip()})
    if not isinstance(payload, list):
        raise CodalError(f"ساختار فهرست سال‌های مالی برای نماد {symbol!r} غیرمنتظره بود.")

    results: list[str] = []
    seen: set[str] = set()
    for value in payload:
        if not isinstance(value, (str, int)):
            continue
        date = str(value).translate(_ASCII_DIGITS).strip().replace("-", "/")
        if not re.fullmatch(r"\d{4}/\d{1,2}/\d{1,2}", date):
            continue
        try:
            normalized = validate_jdate(date, param_name="financial_year")
        except ValueError:
            continue
        if normalized not in seen:
            results.append(normalized)
            seen.add(normalized)
    return results


def find_annual_report(
    symbol: str,
    year_end: str,
    *,
    consolidated: bool | None = None,
    audited: bool | None = None,
    include_subsidiaries: bool = False,
    progress: bool | ProgressCallback | None = False,
    client: Any | None = None,
    use_cache: bool = True,
    store: Any | None = None,
) -> FinancialReport | None:
    """Find one annual income-statement report for an exact fiscal year end.

    ``year_end`` is a Jalali date. Only 12-month statements are searched, and
    the period-end date in the structured datasource must match exactly.
    ``consolidated`` can explicitly select consolidated or standalone reports;
    by default either kind is eligible. Subsidiary publishers are excluded
    unless ``include_subsidiaries=True``. Returns the first matching report in
    Codal's newest-first order, or ``None`` when no matching report is found.
    """
    if not isinstance(symbol, str) or not symbol.strip():
        raise ValueError("symbol باید نماد غیرخالی باشد")
    normalized_year_end = validate_jdate(
        str(year_end).translate(_ASCII_DIGITS), param_name="year_end",
    )
    skipped: list[dict[str, Any]] = []
    reports = _income_statement(
        symbol.strip(),
        # گزارش پس از پایان دوره منتشر می‌شود؛ بدون این، سال‌های قبل از ۱۴۰۱ پیدا نمی‌شدند.
        from_date=normalized_year_end,
        skipped=skipped,
        period_months=12,
        period_end=normalized_year_end,
        max_reports=1,
        consolidated=consolidated,
        audited=audited,
        include_subsidiaries=include_subsidiaries,
        progress=progress,
        client=client,
        use_cache=use_cache,
        store=store,
    )
    for report in reports:
        if report.period_end != normalized_year_end:
            continue
        if consolidated is not None and report.is_consolidated is not consolidated:
            continue
        return report
    if any(entry["reason"] == "network" for entry in skipped):
        raise NetworkError("گزارش منطبق به‌دلیل خطای شبکه خوانده نشد؛ دوباره تلاش کنید.")
    return None


__all__ = ["find_companies", "financial_years", "find_annual_report"]
