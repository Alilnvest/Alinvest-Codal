# یادداشت انتشار 1.10.0

## تغییر رفتاری مهم

فاصلهٔ پیش‌فرض بین درخواست‌های شبکه از صفر به **۱ ثانیه** تغییر کرده است. برای رفتار قبلی:

```python
import alilnvest_codal as cp

cp.configure(min_delay=0, max_delay=0)
```

## قابلیت‌های جدید

- `find_companies`: جست‌وجوی شرکت با نماد یا نام.
- `financial_years`: تاریخ‌های پایان سال مالی یک نماد.
- `find_annual_report`: صورت سود و زیان سالانه با تاریخ پایان دقیق.
- فیلترهای `period_months`، `period_end` و `consolidated` در دریافت صورت‌های مالی.
- سرور MCP اختیاری و فقط‌خواندنی: `pip install "Alilnvest-Codal[mcp]"`.

## رفع اشکال

فهرست کامل در `CHANGELOG.md` آمده است.
