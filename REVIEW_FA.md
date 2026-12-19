# گزارش بازبینی Alilnvest-Codal 1.8.0

## مبنا و دامنه

این نسخه از commit فعلی شاخه‌ی `main` در GitHub با نسخه‌ی `1.7.1` ساخته شده است؛ تغییرات موجود در آن حفظ شده‌اند. فایل `README.md` خروجی با README همان commit از GitHub از نظر SHA-256 عیناً یکسان است. ZIP ارسالی کاربر نسخه‌ی قدیمی‌تر `1.5.4` بود، بنابراین مبنای به‌روزرسانی، شاخه‌ی جدیدتر GitHub بوده است.

این کار در محیط جدا انجام شد و هیچ commit، push، tag یا انتشار PyPI انجام نشده است.

## تغییرهای 1.8.0

- APIهای مستقل صندوق اضافه شده‌اند: `fund_statement`، `fund_income_statement`، `fund_net_assets`، `fund_net_assets_activity` و `fund_cash_flow_statement`.
- شیت هر صورت از منوی خود اطلاعیه پیدا می‌شود؛ شماره‌ی شیت گزارش‌های شرکت‌ها برای صندوق‌ها hardcode نشده است.
- اسکن صندوق در صورت نبود شیت، پیش‌فرض روی ۲۰ اطلاعیه محدود است؛ کاربر می‌تواند `max_scan` را تغییر دهد یا `None` بدهد.
- `NetWorkingAssets` / «گردش خالص دارایی‌ها» هیچ‌وقت به‌عنوان جریان نقد جایگزین نمی‌شود. وقتی شیت جریان نقد وجود ندارد، `skipped` با علت `statement_not_available` پر می‌شود.
- متادیتای اختیاری `statement_kind`، `sheet_id`، `sheet_title` و `sheet_alias` به `FinancialReport` اضافه شده است؛ API شرکت‌ها همچنان قابل استفاده است.
- سازنده‌ی `Letter.from_raw` که در نسخه‌ی مبنا به اشتباه زیر `DataSourceResult` قرار گرفته بود، به کلاس درست منتقل شد. در همان بازبینی، URLهای اختیاری `Letter` nullable شدند.
- نام فایل مجوز به `LICENSE` اصلاح شد تا با `license-files` در `pyproject.toml` تطبیق داشته باشد. راهنمای فارسی با نام UTF-8 خوانا بسته‌بندی می‌شود.
- README دست‌نخورده است؛ راهنمای API جدید در `FUND_SUPPORT_FA.md` آمده است.

## بررسی‌های انجام‌شده در sandbox

- `python -m pytest -q`: **۱۰ تست آفلاین پاس**.
- `ruff check src tests`: **پاس**.
- `mypy src/alilnvest_codal/funds.py src/alilnvest_codal/models.py`: **پاس**.
- `python -m compileall -q src tests`: **پاس**.
- `python -m build --sdist --wheel`: **پاس**.
- `twine check dist/*`: **پاس** برای wheel و sdist.
- import smoke test: نسخه‌ی `1.8.0` و APIهای صندوق و شرکت موجودند.

این تست‌ها آفلاین‌اند و مرز شبکه را mock می‌کنند. اجرای زنده با Codal از این sandbox انجام نشده است؛ لازم است مالک مخزن یک صندوق دیگر را تست کند، مخصوصاً حالتی که واقعاً شیت جریان نقد دارد یا ندارد. دستور و رفتار مورد انتظار در `FUND_SUPPORT_FA.md` نوشته شده است.

## پیش از انتشار عمومی

1. نسخه را در محیط Python خود با یک صندوق دیگر و با آسود اجرا و خروجی شیت‌ها را بررسی کنید.
2. `skipped` را بررسی کنید تا نبود جریان نقد با `statement_not_available` و نه با شیت جایگزین گزارش شود.
3. بعد از تأیید داده‌ی زنده، tag/commit و انتشار PyPI را جداگانه انجام دهید. این پوشه هنوز در GitHub منتشر نشده است.
