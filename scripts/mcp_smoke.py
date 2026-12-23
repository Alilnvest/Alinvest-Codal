#!/usr/bin/env python3
"""تست سرور MCP بدون هیچ سرویس هوش مصنوعی یا کلید API.

سرور به‌صورت محلی اجرا می‌شود و ابزارها مستقیماً از طریق پروتکل MCP فراخوانی می‌شوند.
اجرا: python scripts/mcp_smoke.py [نماد]
"""
from __future__ import annotations

import asyncio
import json
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run(symbol: str) -> int:
    server = StdioServerParameters(
        command=sys.executable,
        args=["-m", "alilnvest_codal.mcp_server"],
        # فاصلهٔ بیشتر تا آزمون پشت‌سرهم به محدودیت نرخ کدال (429) نخورد.
        env={"CODAL_MIN_DELAY": "3", "CODAL_MAX_DELAY": "4", **os.environ},
    )
    failures = 0
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            names = {tool.name for tool in (await session.list_tools()).tools}
            print(f"ابزارها: {len(names)} -> {', '.join(sorted(names))}")

            async def call(tool: str, args: dict):
                nonlocal failures
                try:
                    result = await session.call_tool(tool, args)
                    body = json.loads(result.content[0].text)
                    if result.isError or not body.get("ok") or not body.get("data"):
                        raise AssertionError(body.get("error") or "خروجی خالی است")
                except Exception as exc:
                    failures += 1
                    print(f"FAIL  {tool}: {exc}")
                    return None
                print(f"OK    {tool}")
                return body["data"]

            await call("find_companies", {"query": symbol})
            years = await call("financial_years", {"symbol": symbol})
            await call("search_notices", {"symbol": symbol, "limit": 3})
            await call("financial_statement", {"symbol": symbol, "max_rows": 10})
            await call("monthly_activity", {"symbol": symbol, "max_rows": 10})
            ends = sorted((years or {}).get("year_ends", []), reverse=True)
            past = [y for y in ends if y[:4] < ends[0][:4]]
            if past:
                await call("annual_report", {"symbol": symbol, "year_end": past[0], "max_rows": 10})
            else:
                failures += 1
                print("FAIL  annual_report: سال مالی برای آزمون پیدا نشد")
    print(f"\n{failures} مورد ناموفق")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(run(sys.argv[1] if len(sys.argv) > 1 else "فولاد")))
