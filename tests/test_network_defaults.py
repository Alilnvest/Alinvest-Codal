from __future__ import annotations

import importlib

from alilnvest_codal.config import CodalConfig


def test_modern_client_has_no_automatic_retry_by_default(monkeypatch):
    monkeypatch.delenv("CODAL_MAX_RETRIES", raising=False)

    assert CodalConfig.from_env().max_retries == 0


def test_search_does_not_apply_automatic_symbol_pause(monkeypatch):
    search_module = importlib.import_module("alilnvest_codal.search")

    class Response:
        def json(self):
            return {"Letters": [], "Page": 1}

    monkeypatch.setattr(search_module.http, "get", lambda *args, **kwargs: Response())
    monkeypatch.setattr(
        search_module.http,
        "symbol_pause",
        lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError("unexpected pause")),
    )

    assert list(
        search_module.search_letters(
            "بموتو",
            from_date="1404/01/01",
            to_date="1405/12/29",
            progress=False,
            max_pages=1,
            raise_if_empty=False,
        )
    ) == []


def test_shared_http_rate_default_is_one_request_per_second():
    http_module = importlib.import_module("alilnvest_codal.http")

    assert http_module.DEFAULT_MIN_DELAY == 1.0
    assert http_module.DEFAULT_MAX_DELAY == 1.0


def test_configured_timeout_reaches_requests(monkeypatch):
    http_module = importlib.import_module("alilnvest_codal.http")
    captured: dict = {}

    class Response:
        status_code = 200
        content = b"{}"

    def fake_get(*args, **kwargs):
        captured.update(kwargs)
        return Response()

    monkeypatch.setattr(http_module, "TIMEOUT", 30.0)
    monkeypatch.setattr(http_module, "MAX_RETRIES", 1)
    monkeypatch.setattr(http_module, "_polite_sleep", lambda: None)
    monkeypatch.setattr(http_module, "_wait_out_circuit_breaker", lambda: None)
    monkeypatch.setattr(http_module._session, "get", fake_get)

    http_module.configure(timeout=12.5)
    http_module.get("https://example.test", use_cache=False)

    assert captured["timeout"] == 12.5
