from __future__ import annotations

import builtins
import sys
import types
from types import SimpleNamespace

import pandas as pd
import pytest

from alilnvest_codal import mcp_server as mcp


def test_module_import_does_not_require_mcp_sdk(monkeypatch):
    original_import = builtins.__import__

    def guarded_import(name, *args, **kwargs):
        if name.startswith("mcp"):
            raise ModuleNotFoundError("mcp SDK deliberately hidden")
        return original_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", guarded_import)
    assert callable(mcp.tool_find_companies)
    with pytest.raises(ImportError, match=r'pip install "Alilnvest-Codal\[mcp\]"'):
        mcp.create_server()


def test_frame_serialization_is_json_safe_and_bounded():
    frame = pd.DataFrame([[1, float("nan")], [2, 3]], columns=["عدد", "خالی"])
    result = mcp._frame_payload(frame, max_rows=1)
    assert result["columns"] == ["عدد", "خالی"]
    assert result["rows"] == [[1, None]]
    assert result["total_rows"] == 2
    assert result["truncated"] is True


def test_find_companies_uses_public_api_and_sanitizes_fields(monkeypatch):
    monkeypatch.setattr(mcp, "find_companies", lambda query, limit: [
        SimpleNamespace(symbol="فولاد", name="فولاد مبارکه", market="بورس", company_type="ناشر",
                        industry="فلزات", reporting_type="تولیدی")
    ])
    result = mcp.tool_find_companies("فولاد", limit=1)
    assert result["ok"] is True
    assert result["data"][0]["symbol"] == "فولاد"
    assert "raw" not in result["data"][0]


def test_invalid_limits_fail_before_library_call(monkeypatch):
    def should_not_run(*args, **kwargs):
        raise AssertionError("library call should not happen")

    monkeypatch.setattr(mcp, "search_letters", should_not_run)
    assert mcp.tool_search_notices("فولاد", limit=26)["ok"] is False
    assert mcp.tool_financial_statement("فولاد", statement="other")["error_type"] == "ValueError"
    assert mcp.tool_annual_report("فولاد", "1404/12/29", max_rows=101)["ok"] is False


def test_empty_symbol_is_rejected_before_network_call(monkeypatch):
    def should_not_run(*args, **kwargs):
        raise AssertionError("library call should not happen")

    monkeypatch.setattr(mcp, "search_letters", should_not_run)
    monkeypatch.setattr(mcp, "income_statement", should_not_run)
    monkeypatch.setattr(mcp, "get_monthly_activity", should_not_run)
    assert mcp.tool_search_notices(" ")["error_type"] == "ValueError"
    assert mcp.tool_financial_statement("")["error_type"] == "ValueError"
    assert mcp.tool_monthly_activity("")["error_type"] == "ValueError"


def test_search_notices_uses_bounded_public_search(monkeypatch):
    called = {}

    def fake_search(symbol, **kwargs):
        called.update(symbol=symbol, **kwargs)
        return iter([SimpleNamespace(
            tracing_no=9, symbol=symbol, company_name="شرکت", title="گزارش",
            publish_date_time="1405/01/01", raw={}, has_excel=True, has_pdf=False,
        )])

    monkeypatch.setattr(mcp, "search_letters", fake_search)
    result = mcp.tool_search_notices("فولاد", from_date="1405/01/01", limit=3)
    assert result["ok"] is True
    assert result["data"][0]["tracing_no"] == 9
    assert called["limit"] == 3
    assert called["progress"] is False
    assert called["raise_if_empty"] is False


def test_financial_statement_serializes_report_table(monkeypatch):
    report = SimpleNamespace(
        tracing_no=44, symbol="فولاد", company_name="شرکت", title="صورت سود و زیان",
        period_end="1405/03/31", year_end_to_date="1405/12/29", is_audited=False,
        is_consolidated=False, statement_kind="income", sheet_title="IncomeStatement",
        row_code_df=pd.DataFrame([["درآمد", 12]], columns=["شرح", "مبلغ"]),
    )
    seen = {}

    def fake_income(symbol, **kwargs):
        seen.update(symbol=symbol, **kwargs)
        return [report]

    monkeypatch.setattr(mcp, "income_statement", fake_income)
    result = mcp.tool_financial_statement("فولاد", "income", max_reports=1)
    assert result["ok"] is True
    assert result["data"][0]["table"]["rows"] == [["درآمد", 12]]
    assert seen["max_reports"] == 1
    assert seen["progress"] is False


def test_annual_report_calls_public_discovery_api(monkeypatch):
    monkeypatch.setattr(mcp, "find_annual_report", lambda symbol, year_end, **kwargs: None)
    result = mcp.tool_annual_report("فولاد", "1404/12/29")
    assert result == {"ok": True, "data": None}


def test_monthly_tool_converts_every_table(monkeypatch):
    frame = pd.DataFrame([["محصول", 7]], columns=["شرح", "تعداد"])
    monkeypatch.setattr(mcp, "get_monthly_activity", lambda symbol, tracing_no=None: {
        "meta": {"symbol": symbol, "tracing_no": tracing_no or 5},
        "tables": {"production": [frame]},
        "all_frames": {"محصول": frame},
    })
    result = mcp.tool_monthly_activity("شپنا", tracing_no=5)
    assert result["ok"] is True
    assert result["data"]["tables"]["production"][0]["rows"] == [["محصول", 7]]


def test_create_server_registers_tools_and_main_uses_stdio(monkeypatch):
    registry = {}

    class FakeServer:
        def __init__(self, name, **kwargs):
            registry["server"] = (name, kwargs)

        def tool(self, *, name):
            def register(function):
                registry[name] = function
                return function
            return register

        def run(self, *, transport):
            registry["transport"] = transport

    mcp_package = types.ModuleType("mcp")
    server_package = types.ModuleType("mcp.server")
    fastmcp_package = types.ModuleType("mcp.server.fastmcp")
    fastmcp_package.FastMCP = FakeServer
    monkeypatch.setitem(sys.modules, "mcp", mcp_package)
    monkeypatch.setitem(sys.modules, "mcp.server", server_package)
    monkeypatch.setitem(sys.modules, "mcp.server.fastmcp", fastmcp_package)

    server = mcp.create_server()
    assert server is not None
    assert {"find_companies", "financial_years", "search_notices", "annual_report",
            "financial_statement", "monthly_activity"}.issubset(registry)
    mcp.main()
    assert registry["transport"] == "stdio"
    assert registry["server"] == ("Alilnvest-Codal", {"json_response": True})
