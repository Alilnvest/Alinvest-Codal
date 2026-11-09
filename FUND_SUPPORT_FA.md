# پشتیبانی از صورت‌های مالی صندوق‌ها

از نسخه‌ی 1.8.0 توابع زیر صورتِ موردنظر را از **منوی همان اطلاعیه** پیدا می‌کنند؛ شناسه‌ی شیتِ شرکت‌ها را به صندوق تحمیل نمی‌کنند:

```python
import alilnvest_codal as cp

income = cp.fund_income_statement("آسود", max_reports=3)
net_assets = cp.fund_net_assets("آسود", max_reports=3)
activity = cp.fund_net_assets_activity("آسود", max_reports=3)
cash_flow = cp.fund_cash_flow_statement("آسود", max_reports=3)
```

هر خروجی فهرستی از `FinancialReport` است. فیلدهای `sheet_id`، `sheet_title`، `sheet_alias` و `statement_kind` مشخص می‌کنند کدام شیت انتخاب شده است. مثال:

```python
for report in net_assets:
    print(report.tracing_no, report.sheet_id, report.sheet_title, report.sheet_alias)
    print(report.row_code_df)
```

نوع‌های قابل‌استفاده در `fund_statement(symbol, statement, ...)` عبارت‌اند از `income`، `net_assets`، `net_assets_activity` و `cash_flow`. نام‌های جایگزین `balance_sheet`، `activity` و `cashflow` نیز پذیرفته می‌شوند. برای محدودکردن تعداد اطلاعیه‌هایی که منوهایشان بررسی می‌شوند از `max_scan` استفاده کنید؛ پیش‌فرض ۲۰ اطلاعیه است و `None` یعنی جست‌وجوی بدون سقف.

`net_assets` صورت وضعیت/خالص دارایی صندوق است. `net_assets_activity` صورت گردش خالص دارایی‌هاست و **صورت جریان وجوه نقد نیست**. تابع جریان نقد فقط شیتی را برمی‌گرداند که در منوی همان اطلاعیه به‌عنوان جریان نقد شناخته شود؛ اگر چنین شیتی موجود نباشد، چیزی را به‌جای آن جعل یا جایگزین نمی‌کند.

برای بررسی اطلاعیه‌هایی که شیت موردنظر را نداشته‌اند، پارامتر `skipped` بدهید:

```python
skipped = []
reports = cp.fund_cash_flow_statement("آسود", max_reports=3, skipped=skipped)

for item in skipped:
    print(item["tracing_no"], item["reason"], item["detail"])
```

در اطلاعیه‌های بررسی‌شده‌ی آسود، منو شامل `NetAssets`، `IncomeStatement` و `NetWorkingAssets` بوده است؛ `NetWorkingAssets` گزارش گردش دارایی‌هاست. این مشاهده را نباید بدون بررسی منوی نماد و اطلاعیه‌ی دیگر به همه‌ی صندوق‌ها تعمیم داد. APIهای پیشین `income_statement`، `balance_sheet` و `cash_flow_statement` برای مسیر استاندارد شرکت‌ها حفظ شده‌اند؛ برای صندوق از توابع `fund_*` استفاده کنید.

## بررسی و آزمون

تست‌های جدید مستقل از اینترنت‌اند:

```bash
python -m pip install -e '.[test,quality]'
python -m pytest -q
ruff check src tests
python -m pip install build twine
python -m build --sdist --wheel
twine check dist/*
```

برای اعتبارسنجی نهایی روی کدال واقعی، یک نماد صندوق دیگر را انتخاب کنید و منوی صورت‌های مالی چند اطلاعیه‌ی آن را با `list_sheets` چاپ کنید؛ در صورت وجود شیتِ جریان نقد، `fund_cash_flow_statement` باید همان عنوان/alias و شناسه‌ی همان اطلاعیه را برگرداند. اگر وجود ندارد، خروجی باید خالی باشد و `skipped` دلیل `statement_not_available` ثبت کند.
