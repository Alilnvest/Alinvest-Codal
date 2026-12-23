#!/usr/bin/env python3
"""تست زندهٔ پیش از انتشار (نیازمند اینترنت و دسترسی به کدال).

اجرا: python scripts/live_smoke.py [نماد]
کد خروج صفر یعنی همهٔ بررسی‌ها موفق بوده‌اند.
"""
from __future__ import annotations

import sys

import alilnvest_codal as cp


def main(symbol: str = "فولاد") -> int:
    failures = 0

    def check(name, func):
        nonlocal failures
        try:
            value = func()
            if not value:
                raise AssertionError("خروجی خالی است")
        except Exception as exc:
            failures += 1
            print(f"FAIL  {name}: {type(exc).__name__}: {exc}")
            return None
        print(f"OK    {name}")
        return value

    def companies():
        found = cp.find_companies(symbol)
        # نام بازار و صنعت هم باید پر شوند تا تغییر ساختار پاسخ دیده شود.
        if found and not (found[0].market and found[0].industry):
            raise AssertionError(f"metadata ناقص: {found[0].raw}")
        return found

    check("find_companies", companies)
    years = check("financial_years", lambda: cp.financial_years(symbol))
    if years:
        today_year = max(years)[:4]
        past = sorted((y for y in years if y[:4] < today_year), reverse=True)
        if past:
            check(f"find_annual_report {past[0]}",
                  lambda: cp.find_annual_report(symbol, past[0]) is not None)
    check("search_letters", lambda: list(cp.search_letters(symbol, limit=3, progress=False)))
    check("income_statement", lambda: cp.income_statement(symbol, max_reports=1, progress=False))
    check("balance_sheet", lambda: cp.balance_sheet(symbol, max_reports=1, progress=False))
    check("cash_flow_statement",
          lambda: cp.cash_flow_statement(symbol, max_reports=1, progress=False))
    check("monthly_activity", lambda: cp.get_monthly_activity(symbol)["tables"])
    print(f"\n{failures} مورد ناموفق")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:2]))
