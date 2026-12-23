"""اختیاری: سرور MCP فقط‌خواندنی برای Alilnvest-Codal.

این ماژول SDK مربوط به MCP را فقط داخل ``create_server`` بارگذاری می‌کند؛ در نتیجه
نصب و import عادی کتابخانه به وابستگی MCP احتیاج ندارد.
"""
from __future__ import annotations

import json
import math
import warnings
from dataclasses import asdict, is_dataclass
from datetime import date, datetime
from typing import Any

from . import (
    NewerReportSkippedWarning,
    balance_sheet,
    cash_flow_statement,
    find_annual_report,
    find_companies,
    financial_years,
    get_monthly_activity,
    income_statement,
    search_letters,
)

_MAX_OUTPUT_CHARS = 30_000
_MAX_ROWS = 100
_MAX_COLUMNS = 40
_MAX_SEARCH_RESULTS = 25


def _json_safe(value: Any) -> Any:
    """تبدیل مقادیر کتابخانه/pandas به ساختار JSON-safe بدون raw payload."""
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    if is_dataclass(value):
        return _json_safe(asdict(value))
    if hasattr(value, "item") and callable(value.item):
        try:
            return _json_safe(value.item())
        except (TypeError, ValueError):
            pass
    try:
        import pandas as pd
        missing = pd.isna(value)
        if missing is pd.NA or (not hasattr(missing, "__len__") and bool(missing)):
            return None
    except (ImportError, TypeError, ValueError):
        pass
    if isinstance(value, dict):
        return {str(key): _json_safe(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [_json_safe(item) for item in value]
    return str(value)


def _frame_payload(frame: Any, *, max_rows: int) -> dict[str, Any]:
    """نمایش فشردهٔ DataFrame با سقف صریح ردیف و ستون."""
    if frame is None:
        return {"columns": [], "rows": [], "total_rows": 0, "truncated": False}
    columns = list(frame.columns[:_MAX_COLUMNS])
    selected = frame.iloc[:max_rows, :_MAX_COLUMNS]
    rows = [[_json_safe(cell) for cell in row] for row in selected.itertuples(index=False, name=None)]
    total_rows = int(frame.shape[0])
    total_columns = int(frame.shape[1])
    return {
        "index_name": str(frame.index.name) if frame.index.name is not None else None,
        "index": [_json_safe(item) for item in frame.index[:max_rows]],
        "columns": [str(column) for column in columns],
        "rows": rows,
        "total_rows": total_rows,
        "total_columns": total_columns,
        "truncated": total_rows > len(rows) or total_columns > len(columns),
    }


def _report_payload(report: Any, *, max_rows: int) -> dict[str, Any]:
    return {
        "tracing_no": _json_safe(report.tracing_no),
        "symbol": _json_safe(report.symbol),
        "company_name": _json_safe(report.company_name),
        "title": _json_safe(report.title),
        "period_end": _json_safe(report.period_end),
        "year_end": _json_safe(report.year_end_to_date),
        "is_audited": _json_safe(report.is_audited),
        "is_consolidated": _json_safe(report.is_consolidated),
        "statement_kind": _json_safe(report.statement_kind),
        "sheet_title": _json_safe(report.sheet_title),
        "table": _frame_payload(report.row_code_df, max_rows=max_rows),
    }


def _size(value: Any) -> int:
    return len(json.dumps(value, ensure_ascii=False, separators=(",", ":")))


def _tables(value: Any) -> list[dict[str, Any]]:
    """همهٔ جدول‌های داخل پاسخ."""
    if isinstance(value, dict):
        if "rows" in value and "truncated" in value:
            return [value]
        return [t for item in value.values() for t in _tables(item)]
    if isinstance(value, list):
        return [t for item in value for t in _tables(item)]
    return []


def _bounded(payload: Any) -> dict[str, Any]:
    """اعمال سقف پاسخ؛ ابتدا ردیف جدول‌ها کوتاه می‌شود، نه اینکه کل پاسخ رد شود."""
    result = _json_safe(payload)
    while _size(result) > _MAX_OUTPUT_CHARS:
        tables = [t for t in _tables(result) if t["rows"]]
        if not tables:
            return {
                "ok": False,
                "error": "پاسخ از سقف ۳۰٬۰۰۰ نویسهٔ افزونه بیشتر شد؛ دامنهٔ درخواست را کوچک‌تر کنید.",
                "max_output_chars": _MAX_OUTPUT_CHARS,
            }
        longest = max(len(t["rows"]) for t in tables)
        for t in tables:
            if len(t["rows"]) == longest:
                t["rows"] = t["rows"][: longest // 2]
                if "index" in t:
                    t["index"] = t["index"][: longest // 2]
                t["truncated"] = True
    return result


def _execute(operation: Any) -> dict[str, Any]:
    try:
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always")
            data = operation()
        payload: dict[str, Any] = {"ok": True, "data": data}
        # مدل باید بداند گزارش جدیدتری رد شده است.
        notes = [str(w.message) for w in caught if issubclass(w.category, NewerReportSkippedWarning)]
        if notes:
            payload["warnings"] = notes
        return _bounded(payload)
    except Exception as exc:  # پروتکل زنده می‌ماند؛ traceback یا پاسخ خام برنمی‌گردد
        return {"ok": False, "error": str(exc), "error_type": type(exc).__name__}


def _symbol_validation(symbol: str) -> dict[str, Any] | None:
    if not isinstance(symbol, str) or not symbol.strip():
        return {"ok": False, "error": "symbol باید نماد غیرخالی باشد.", "error_type": "ValueError"}
    return None


def tool_find_companies(query: str, limit: int = 10) -> dict[str, Any]:
    """جست‌وجوی شرکت بر اساس نماد یا نام؛ حداکثر ۱۰ نتیجهٔ رتبه‌بندی‌شده."""
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= 10:
        return {"ok": False, "error": "limit باید عددی بین ۱ و ۱۰ باشد.", "error_type": "ValueError"}
    return _execute(lambda: [
        {"symbol": row.symbol, "name": row.name, "market": row.market,
         "company_type": row.company_type, "industry": row.industry,
         "reporting_type": row.reporting_type}
        for row in find_companies(query, limit=limit)
    ])


def tool_financial_years(symbol: str) -> dict[str, Any]:
    """دریافت تاریخ‌های پایان سال مالی ثبت‌شده برای یک نماد دقیق."""
    return _execute(lambda: {"symbol": symbol, "year_ends": financial_years(symbol)})


def tool_search_notices(
    symbol: str,
    from_date: str | None = None,
    to_date: str | None = None,
    title_contains: str | None = None,
    limit: int = 10,
) -> dict[str, Any]:
    """جست‌وجوی محدود اطلاعیه‌های نماد در بازهٔ تاریخ شمسی؛ حداکثر ۲۵ نتیجه."""
    invalid_symbol = _symbol_validation(symbol)
    if invalid_symbol:
        return invalid_symbol
    if not isinstance(limit, int) or isinstance(limit, bool) or not 1 <= limit <= _MAX_SEARCH_RESULTS:
        return {"ok": False, "error": "limit باید عددی بین ۱ و ۲۵ باشد.", "error_type": "ValueError"}

    def run() -> list[dict[str, Any]]:
        notices = search_letters(
            symbol, from_date=from_date, to_date=to_date,
            title_contains=title_contains, limit=limit, progress=False,
            raise_if_empty=False,
        )
        return [{
            "tracing_no": row.tracing_no, "symbol": row.symbol,
            "company_name": row.company_name, "title": row.title,
            "publish_date_time": row.publish_date_time,
            "period_end": row.raw.get("PeriodEndToDate") or row.raw.get("periodEndToDate"),
            "has_excel": row.has_excel, "has_pdf": row.has_pdf,
        } for row in notices]
    return _execute(run)


def tool_annual_report(
    symbol: str,
    year_end: str,
    consolidated: bool | None = None,
    audited: bool | None = None,
    max_rows: int = 50,
) -> dict[str, Any]:
    """یافتن صورت مالی سالانه با تاریخ پایان دقیق؛ جدول حداکثر ۱۰۰ ردیف."""
    invalid_symbol = _symbol_validation(symbol)
    if invalid_symbol:
        return invalid_symbol
    if not isinstance(max_rows, int) or isinstance(max_rows, bool) or not 1 <= max_rows <= _MAX_ROWS:
        return {"ok": False, "error": "max_rows باید عددی بین ۱ و ۱۰۰ باشد.", "error_type": "ValueError"}

    def run() -> Any:
        report = find_annual_report(
            symbol, year_end, consolidated=consolidated, audited=audited, progress=False,
        )
        return None if report is None else _report_payload(report, max_rows=max_rows)
    return _execute(run)


def tool_financial_statement(
    symbol: str,
    statement: str = "income",
    from_date: str | None = None,
    max_reports: int = 1,
    max_rows: int = 50,
) -> dict[str, Any]:
    """دریافت سودوزیان، ترازنامه یا جریان نقد با سقف گزارش و ردیف مشخص."""
    invalid_symbol = _symbol_validation(symbol)
    if invalid_symbol:
        return invalid_symbol
    if statement not in {"income", "balance", "cashflow"}:
        return {"ok": False, "error": "statement باید یکی از income، balance یا cashflow باشد.", "error_type": "ValueError"}
    if not isinstance(max_reports, int) or isinstance(max_reports, bool) or not 1 <= max_reports <= 5:
        return {"ok": False, "error": "max_reports باید عددی بین ۱ و ۵ باشد.", "error_type": "ValueError"}
    if not isinstance(max_rows, int) or isinstance(max_rows, bool) or not 1 <= max_rows <= _MAX_ROWS:
        return {"ok": False, "error": "max_rows باید عددی بین ۱ و ۱۰۰ باشد.", "error_type": "ValueError"}
    api = {"income": income_statement, "balance": balance_sheet,
           "cashflow": cash_flow_statement}[statement]

    def run() -> list[dict[str, Any]]:
        reports = api(symbol, from_date=from_date, max_reports=max_reports, progress=False)
        return [_report_payload(report, max_rows=max_rows) for report in reports[:max_reports]]
    return _execute(run)


def tool_monthly_activity(
    symbol: str,
    tracing_no: int | None = None,
    max_rows: int = 50,
) -> dict[str, Any]:
    """خواندن گزارش فعالیت ماهانه؛ همهٔ جدول‌ها با سقف ۱۰۰ ردیف در هر جدول."""
    invalid_symbol = _symbol_validation(symbol)
    if invalid_symbol:
        return invalid_symbol
    if not isinstance(max_rows, int) or isinstance(max_rows, bool) or not 1 <= max_rows <= _MAX_ROWS:
        return {"ok": False, "error": "max_rows باید عددی بین ۱ و ۱۰۰ باشد.", "error_type": "ValueError"}

    def run() -> dict[str, Any]:
        result = get_monthly_activity(symbol, tracing_no=tracing_no)
        return {
            "meta": _json_safe(result["meta"]),
            "tables": {
                name: [_frame_payload(frame, max_rows=max_rows) for frame in frames]
                for name, frames in result["tables"].items()
            },
        }
    return _execute(run)


def create_server() -> Any:
    """ساخت MCP server؛ SDK اختیاری فقط در همین نقطه import می‌شود."""
    try:
        from mcp.server.fastmcp import FastMCP
    except ImportError as exc:
        raise ImportError(
            "افزونهٔ MCP نصب نیست؛ برای فعال‌سازی اجرا کنید: "
            'python -m pip install "Alilnvest-Codal[mcp]"'
        ) from exc

    server = FastMCP("Alilnvest-Codal", json_response=True)
    server.tool(name="find_companies")(tool_find_companies)
    server.tool(name="financial_years")(tool_financial_years)
    server.tool(name="search_notices")(tool_search_notices)
    server.tool(name="annual_report")(tool_annual_report)
    server.tool(name="financial_statement")(tool_financial_statement)
    server.tool(name="monthly_activity")(tool_monthly_activity)
    return server


def main() -> None:
    """اجرای سرور محلی از طریق stdio؛ هیچ پورت شبکه‌ای باز نمی‌شود."""
    create_server().run(transport="stdio")


__all__ = [
    "create_server", "main", "tool_find_companies", "tool_financial_years",
    "tool_search_notices", "tool_annual_report", "tool_financial_statement",
    "tool_monthly_activity",
]


if __name__ == "__main__":
    main()
