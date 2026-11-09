# Alilnvest-Codal 1.8.0 — چک‌لیست انتشار

## بررسی محلی

- [x] نسخه‌ی `pyproject.toml` و `src/alilnvest_codal/_version.py` روی `1.8.0` هماهنگ‌اند.
- [x] README با فایل README فعلی مخزن GitHub بایت‌به‌بایت یکسان است.
- [x] تست‌های آفلاین صندوق‌ها و سازنده‌ی `Letter.from_raw` پاس شدند.
- [x] Ruff و `compileall` پاس شدند.
- [x] Mypy روی ماژول صندوق و مدل‌ها پاس شد.
- [x] Wheel و sdist ساخته شدند و `twine check` پاس شد.
- [x] APIهای استاندارد شرکت تغییر رفتاری نکردند؛ آزمون مستقل مسیرهای شرکت را هم بررسی می‌کند.

## تأیید لازم پیش از انتشار

- [ ] اجرای زنده‌ی `fund_net_assets` و `fund_net_assets_activity` روی آسود و مقایسه‌ی عنوان/alias/TracingNo با کدال.
- [ ] اجرای زنده‌ی `fund_cash_flow_statement` روی یک صندوق دیگر؛ اگر جریان نقد در منوی اطلاعیه نباشد، خروجی باید خالی باشد و `skipped` دلیل `statement_not_available` داشته باشد.
- [ ] تأیید مالکیت نام distribution و سپس انتشار PyPI به‌صورت دستی.
- [ ] ساخت tag `v1.8.0` و push به GitHub به‌صورت جداگانه و پس از بازبینی مالک مخزن.

## دستورات بازتولید بررسی محلی

```bash
python -m pip install -e '.[test,quality]'
python -m pytest -q
ruff check src tests
mypy src/alilnvest_codal/funds.py src/alilnvest_codal/models.py
python -m compileall -q src tests
python -m pip install build twine
python -m build --sdist --wheel
twine check dist/*
```
