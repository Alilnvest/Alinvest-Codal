import warnings
import pytest
import requests
import alilnvest_codal as cp
from alilnvest_codal import discovery, http, mcp_server, reports, search


def _letter():
    return search._letter_from_raw({"TracingNo": 1, "Symbol": "فولاد",
                                    "Title": "صورت‌های مالی سال مالی منتهی به 1399/12/30"})


def test_old_fiscal_year_is_searched_from_its_end(monkeypatch):
    seen = {}
    monkeypatch.setattr(discovery, "_income_statement", lambda s, **k: seen.update(k) or [])
    assert cp.find_annual_report("فولاد", "1399/12/30") is None
    assert seen["from_date"] == "1399/12/30"


def test_network_failure_is_not_reported_as_missing(monkeypatch):
    def down(*a, **k):
        raise cp.NetworkError("down")
    monkeypatch.setattr(reports, "search_letters", lambda *a, **k: iter([_letter()]))
    monkeypatch.setattr(reports, "get_datasource", down)
    with pytest.raises(cp.NetworkError):
        cp.find_annual_report("فولاد", "1399/12/30")


def test_persian_digits_in_period_end(monkeypatch):
    monkeypatch.setattr(reports, "search_letters", lambda *a, **k: iter([_letter()]))
    monkeypatch.setattr(reports, "get_datasource",
                        lambda *a, **k: {"periodEndToDate": "۱۳۹۹/۱۲/۳۰", "sheets": []})
    assert cp.find_annual_report("فولاد", "1399/12/30") is not None


def test_invisible_query_is_rejected():
    with pytest.raises(ValueError):
        cp.find_companies("\u200c")


def test_invalid_lookup_response_is_not_cached(monkeypatch):
    calls = []
    def get(*a, **k):
        calls.append(1)
        r = requests.Response()
        r.status_code, r._content = 200, b"<html>maintenance</html>"
        return r
    cp.clear_cache()
    monkeypatch.setattr(http, "MIN_DELAY", 0.0)
    monkeypatch.setattr(http, "MAX_DELAY", 0.0)
    monkeypatch.setattr(http._session, "get", get)
    for _ in range(2):
        with pytest.raises(cp.CodalError):
            cp.financial_years("فولاد")
    assert len(calls) == 2


@pytest.mark.parametrize("kwargs,expected", [({"min_delay": 2}, (2, 2)), ({"max_delay": 0}, (0, 0))])
def test_single_delay_argument(monkeypatch, kwargs, expected):
    monkeypatch.setattr(http, "MIN_DELAY", 1.0)
    monkeypatch.setattr(http, "MAX_DELAY", 1.0)
    http.configure(**kwargs)
    assert (http.MIN_DELAY, http.MAX_DELAY) == expected


def test_mcp_truncates_instead_of_failing():
    table = {"rows": [["x" * 100] * 8] * 100, "index": list(range(100)), "truncated": False}
    out = mcp_server._execute(lambda: [dict(table) for _ in range(5)])
    assert out["ok"] and out["data"][0]["truncated"] and out["data"][0]["rows"]


def test_mcp_forwards_skipped_report_warning():
    def op():
        warnings.warn(cp.NewerReportSkippedWarning("skipped", symbol="x", skipped=[], returned=1))
        return []
    assert mcp_server._execute(op)["warnings"] == ["skipped"]


def test_lookup_requests_ask_for_json(monkeypatch):
    seen = {}

    def get(url, **kwargs):
        seen.update(kwargs)
        r = requests.Response()
        r.status_code, r._content = 200, b"[]"
        return r

    monkeypatch.setattr(http, "get", get)
    cp.financial_years("فولاد")
    assert seen["headers"]["Accept"].startswith("application/json")


def test_rate_limit_message_has_no_zero_wait(monkeypatch):
    def get(*args, **kwargs):
        r = requests.Response()
        r.status_code, r._content = 429, b""
        return r

    for name in ("MIN_DELAY", "MAX_DELAY", "CIRCUIT_COOLDOWN_SECONDS", "RATE_LIMIT_PENALTY_SECONDS"):
        monkeypatch.setattr(http, name, 0.0)
    monkeypatch.setattr(http, "MAX_RETRIES", 1)
    monkeypatch.setattr(http._session, "get", get)
    with pytest.raises(cp.RateLimitError) as info:
        http.get("https://example.invalid/limit", use_cache=False)
    assert "0.0" not in str(info.value)
