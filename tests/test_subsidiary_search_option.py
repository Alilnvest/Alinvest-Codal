from __future__ import annotations

import pytest

from alilnvest_codal import reports
from alilnvest_codal.models import Letter


def _letter() -> Letter:
    return Letter(
        tracing_no=1651111,
        symbol="بموتو",
        company_name="موتوژن",
        title="صورتهای مالی سال مالی منتهی به 1405/06/31",
        letter_code="ن-۱",
        sent_date_time="2026-01-01",
        publish_date_time="2026-01-01",
        has_html=True,
        has_excel=False,
        has_pdf=False,
        has_xbrl=False,
        has_attachment=False,
        url="https://www.codal.ir/Reports/Decision.aspx?TracingNo=1651111",
        attachment_url=None,
        pdf_url=None,
        excel_url=None,
    )


def _datasource() -> dict:
    return {
        "periodEndToDate": "1405/06/31",
        "sheets": [
            {
                "aliasName": "IncomeStatement",
                "title_Fa": "صورت سود و زیان",
                "tables": [
                    {
                        "cells": [
                            {"rowCode": 1, "rowSequence": 1, "columnSequence": 1, "value": "شرح"},
                            {"rowCode": 1, "rowSequence": 1, "columnSequence": 2, "value": "مبلغ"},
                        ]
                    }
                ],
            }
        ],
    }


@pytest.mark.parametrize("include_subsidiaries", [False, True])
def test_subsidiary_option_reaches_sequential_search(monkeypatch, include_subsidiaries):
    search_options: dict = {}
    monkeypatch.setattr(
        "alilnvest_codal.reports.search_letters",
        lambda *args, **kwargs: (search_options.update(kwargs) or iter([_letter()])),
    )
    monkeypatch.setattr("alilnvest_codal.reports.get_datasource", lambda *args, **kwargs: _datasource())

    result = reports.income_statement(
        "بموتو",
        include_subsidiaries=include_subsidiaries,
        max_reports=1,
        progress=False,
    )

    assert search_options["childs"] is include_subsidiaries
    assert [report.tracing_no for report in result] == [1651111]


def test_subsidiary_option_reaches_parallel_search(monkeypatch):
    search_options: dict = {}
    monkeypatch.setattr(
        "alilnvest_codal.reports.search_letters",
        lambda *args, **kwargs: (search_options.update(kwargs) or iter([_letter()])),
    )
    monkeypatch.setattr("alilnvest_codal.reports.get_datasource", lambda *args, **kwargs: _datasource())

    result = reports.income_statement(
        "بموتو",
        include_subsidiaries=True,
        max_concurrency=2,
        progress=False,
    )

    assert search_options["childs"] is True
    assert [report.tracing_no for report in result] == [1651111]
