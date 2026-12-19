"""Fund-specific financial statements discovered from each notice's sheet menu.

Investment funds do not necessarily use the standard company sheet IDs. This
module selects sheets by their Codal alias/title for each notice and deliberately
keeps net-assets activity separate from a cash-flow statement.
"""

from __future__ import annotations

import logging
from collections.abc import Iterable
from typing import Any, Literal

from .datasource import get_datasource
from .exceptions import DataSourceError, NetworkError, RateLimitError
from .frames import cells_to_dataframe
from .models import FinancialReport, Letter
from .progress import ProgressCallback
from .reports import looks_like_financial_report
from .search import (
    CATEGORY_ANNUAL_FINANCIAL_STATEMENTS,
    LETTER_TYPE_INTERIM_FINANCIAL_STATEMENTS,
    search_letters,
)
from .sheets import SheetOption, list_sheets
from .utils import get_ci, is_consolidated_title, normalize_alias, normalize_fa

logger = logging.getLogger("alilnvest_codal.funds")

FundStatement = Literal["income", "net_assets", "net_assets_activity", "cash_flow"]
DEFAULT_FUND_MAX_SCAN = 20

_STATEMENT_ALIASES: dict[str, frozenset[str]] = {
    "income": frozenset({"incomestatement", "consolidatedincomestatement"}),
    "net_assets": frozenset({"netassets", "consolidatednetassets"}),
    "net_assets_activity": frozenset({"networkingassets", "consolidatednetworkingassets"}),
    "cash_flow": frozenset({"cashflow", "consolidatedcashflow"}),
}
_STATEMENT_TITLES: dict[str, tuple[str, ...]] = {
    "income": (normalize_fa("سود و زیان"),),
    "net_assets": (normalize_fa("خالص دارایی"),),
    "net_assets_activity": (normalize_fa("گردش خالص دارایی"),),
    "cash_flow": (normalize_fa("جریان نقد"), normalize_fa("وجوه نقد")),
}

_STATEMENT_SYNONYMS = {
    "income_statement": "income",
    "balance": "net_assets",
    "balance_sheet": "net_assets",
    "activity": "net_assets_activity",
    "fund_activity": "net_assets_activity",
    "cashflow": "cash_flow",
}


def _canonical_statement(statement: str) -> FundStatement:
    value = str(statement).strip().lower().replace("-", "_").replace(" ", "_")
    value = _STATEMENT_SYNONYMS.get(value, value)
    if value not in _STATEMENT_ALIASES:
        choices = ", ".join(_STATEMENT_ALIASES)
        raise ValueError(f"statement باید یکی از این‌ها باشد: {choices}؛ مقدار دریافتی: {statement!r}")
    return value  # type: ignore[return-value]


def _title_matches(statement: FundStatement, title: str) -> bool:
    normalized = normalize_fa(title)
    if not normalized:
        return False
    if statement == "income":
        return any(marker in normalized for marker in _STATEMENT_TITLES[statement])
    if statement == "net_assets_activity":
        return any(marker in normalized for marker in _STATEMENT_TITLES[statement])
    if statement == "net_assets":
        return (any(marker in normalized for marker in _STATEMENT_TITLES[statement])
                and normalize_fa("گردش") not in normalized)
    if statement == "cash_flow":
        has_cash_flow_terms = (
            (normalize_fa("جریان") in normalized and normalize_fa("نقد") in normalized)
            or (normalize_fa("وجوه") in normalized and normalize_fa("نقد") in normalized)
            or any(marker in normalized for marker in _STATEMENT_TITLES[statement])
        )
        return has_cash_flow_terms and normalize_fa("گردش خالص دارایی") not in normalized
    return False


def find_fund_sheet(sheets: Iterable[SheetOption], statement: str) -> SheetOption | None:
    """Find a fund statement from the menu's displayed title.

    Sheet IDs are intentionally not part of the selection rules because they
    vary across report templates and are only meaningful within one notice.
    ``SheetOption`` represents the menu, which does not expose aliasName; the
    returned datasource alias is checked after downloading the selected sheet.
    """
    kind = _canonical_statement(statement)
    options = list(sheets)
    for option in options:
        if normalize_alias(option.title) in _STATEMENT_ALIASES[kind]:
            return option
    for option in options:
        if _title_matches(kind, option.title):
            return option
    return None


def _datasource_sheet_metadata(datasource: dict[str, Any]) -> tuple[str | None, str | None]:
    for sheet in get_ci(datasource, "sheets") or []:
        if isinstance(sheet, dict):
            alias = get_ci(sheet, "aliasName")
            title = get_ci(sheet, "title_Fa")
            return (str(alias) if alias is not None else None,
                    str(title) if title is not None else None)
    return None, None


def _cells(datasource: dict[str, Any]) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for sheet in get_ci(datasource, "sheets") or []:
        for table in get_ci(sheet, "tables") or []:
            result.extend(get_ci(table, "cells") or [])
    return result


def _record_skip(
    skipped: list[dict[str, Any]] | None,
    letter: Letter,
    order: int,
    reason: str,
    detail: str,
    *,
    sheet_id: str | None = None,
) -> None:
    entry: dict[str, Any] = {
        "tracing_no": letter.tracing_no,
        "title": letter.title or "",
        "reason": reason,
        "detail": detail,
        "order": order,
    }
    if sheet_id is not None:
        entry["sheet_id"] = sheet_id
    if skipped is not None:
        skipped.append(entry)


def fund_statement(
    symbol: str,
    statement: FundStatement | str,
    *,
    from_date: str | None = None,
    to_date: str | None = None,
    audited: bool | None = None,
    max_reports: int | None = None,
    max_scan: int | None = DEFAULT_FUND_MAX_SCAN,
    progress: bool | ProgressCallback | None = True,
    client: Any | None = None,
    use_cache: bool = True,
    store: Any | None = None,
    skipped: list[dict[str, Any]] | None = None,
) -> list[FinancialReport]:
    """Fetch one fund statement using the sheet menu of each matching notice.

    Supported kinds are ``income``, ``net_assets``, ``net_assets_activity`` and
    ``cash_flow``. In particular, ``net_assets_activity`` is never treated as
    cash flow. If a notice has no cash-flow sheet, it is recorded as
    ``statement_not_available`` in ``skipped`` and no substitute sheet is used.

    The returned reports are ordinary :class:`FinancialReport` objects with
    ``statement_kind``, ``sheet_id``, ``sheet_title`` and ``sheet_alias`` set.
    """
    kind = _canonical_statement(statement)
    if max_reports is not None and max_reports < 0:
        raise ValueError("max_reports باید نامنفی باشد")
    if max_scan is not None and max_scan < 0:
        raise ValueError("max_scan باید نامنفی باشد")
    if max_reports == 0 or max_scan == 0:
        return []

    reports: list[FinancialReport] = []
    order = -1
    scanned = 0
    scan_limit_reached = False
    local_skipped: list[dict[str, Any]] = []
    report_orders: list[int] = []
    for letter in search_letters(
        symbol,
        from_date=from_date,
        to_date=to_date,
        category=CATEGORY_ANNUAL_FINANCIAL_STATEMENTS,
        letter_type=LETTER_TYPE_INTERIM_FINANCIAL_STATEMENTS,
        audited=audited,
        progress=progress,
        client=client,
        use_cache=use_cache,
        raise_if_empty=False,
    ):
        if not looks_like_financial_report(letter.title):
            continue
        if max_reports is not None and len(reports) >= max_reports:
            break
        if max_scan is not None and scanned >= max_scan:
            scan_limit_reached = True
            break
        scanned += 1
        order += 1

        try:
            sheet_options = list_sheets(letter, client=client, use_cache=use_cache)
        except RateLimitError:
            raise
        except NetworkError as exc:
            logger.warning("منوی شیت صندوق خوانده نشد (TracingNo=%s): %s", letter.tracing_no, exc)
            _record_skip(local_skipped, letter, order, "network", str(exc))
            continue

        option = find_fund_sheet(sheet_options, kind)
        if option is None:
            detail = f"شیتِ {kind} در منوی این اطلاعیه پیدا نشد؛ جایگزین مشابه انتخاب نشد."
            logger.info("شیت صندوق موجود نیست (TracingNo=%s، statement=%s)", letter.tracing_no, kind)
            _record_skip(local_skipped, letter, order, "statement_not_available", detail)
            continue

        try:
            datasource = get_datasource(
                letter,
                sheet_id=option.sheet_id,
                client=client,
                use_cache=use_cache,
                store=store,
            )
        except RateLimitError:
            raise
        except DataSourceError as exc:
            _record_skip(local_skipped, letter, order, "no_datasource", str(exc), sheet_id=option.sheet_id)
            continue
        except NetworkError as exc:
            logger.warning("دریافت شیت صندوق شکست خورد (TracingNo=%s، SheetId=%s): %s",
                           letter.tracing_no, option.sheet_id, exc)
            _record_skip(local_skipped, letter, order, "network", str(exc), sheet_id=option.sheet_id)
            continue

        alias, datasource_title = _datasource_sheet_metadata(datasource)
        actual_alias = normalize_alias(alias)
        known_actual_kind = next(
            (candidate for candidate, aliases in _STATEMENT_ALIASES.items() if actual_alias in aliases),
            None,
        )
        if known_actual_kind is not None and known_actual_kind != kind:
            detail = (f"شیتِ درخواستی {kind} بود، اما datasource با alias={alias!r} "
                      f"به‌عنوان {known_actual_kind} شناخته شد؛ پاسخِ مشکوک رد شد.")
            logger.warning("شیت صندوق رد شد (TracingNo=%s، SheetId=%s): %s",
                           letter.tracing_no, option.sheet_id, detail)
            _record_skip(local_skipped, letter, order, "rejected", detail, sheet_id=option.sheet_id)
            continue

        report_cells = _cells(datasource)
        if not report_cells:
            detail = f"شیت {option.sheet_id} ({option.title}) datasource دارد اما سلولِ قابل‌استفاده ندارد."
            _record_skip(local_skipped, letter, order, "empty_sheet", detail, sheet_id=option.sheet_id)
            continue

        reports.append(FinancialReport(
            tracing_no=letter.tracing_no,
            symbol=letter.symbol,
            company_name=letter.company_name,
            title=letter.title or "",
            sent_date_time=letter.sent_date_time or "",
            publish_date_time=letter.publish_date_time or "",
            is_audited=get_ci(datasource, "isAudited"),
            is_consolidated=is_consolidated_title(letter.title),
            period_end_to_date=get_ci(datasource, "periodEndToDate"),
            year_end_to_date=get_ci(datasource, "yearEndToDate"),
            row_code_df=cells_to_dataframe(report_cells),
            raw=datasource,
            statement_kind=kind,
            sheet_id=option.sheet_id,
            sheet_title=option.title or datasource_title,
            sheet_alias=alias,
        ))
        report_orders.append(order)

    if skipped is not None:
        skipped.extend(local_skipped)
    if scan_limit_reached:
        logger.info(
            "%s: برای %s سقف اسکن %d اطلاعیه رسید؛ برای جست‌وجوی بیشتر max_scan را افزایش دهید یا None بگذارید.",
            symbol, kind, max_scan,
        )
    if reports:
        first_report_order = min(report_orders)
        newer = [entry for entry in local_skipped if entry["order"] < first_report_order]
        if newer:
            details = "; ".join(
                f"TracingNo={entry.get('tracing_no')} ({entry.get('reason')})" for entry in newer[:5]
            )
            logger.warning(
                "%s: برای %s، %d اطلاعیه‌ی جدیدتر قابل‌استفاده نبود؛ خروجی شامل گزارش قدیمی‌تر است: %s",
                symbol, kind, len(newer), details,
            )
    return reports


def fund_income_statement(symbol: str, **kwargs: Any) -> list[FinancialReport]:
    """Fetch fund income statements by each notice's menu/alias."""
    return fund_statement(symbol, "income", **kwargs)


def fund_net_assets(symbol: str, **kwargs: Any) -> list[FinancialReport]:
    """Fetch fund net-assets statements (the fund equivalent of a balance sheet)."""
    return fund_statement(symbol, "net_assets", **kwargs)


def fund_net_assets_activity(symbol: str, **kwargs: Any) -> list[FinancialReport]:
    """Fetch the fund's net-assets activity report; this is not a cash-flow statement."""
    return fund_statement(symbol, "net_assets_activity", **kwargs)


def fund_cash_flow_statement(symbol: str, **kwargs: Any) -> list[FinancialReport]:
    """Fetch a real cash-flow sheet if present; never substitute net-assets activity."""
    return fund_statement(symbol, "cash_flow", **kwargs)


__all__ = [
    "FundStatement",
    "find_fund_sheet",
    "fund_statement",
    "fund_income_statement",
    "fund_net_assets",
    "fund_net_assets_activity",
    "fund_cash_flow_statement",
]
