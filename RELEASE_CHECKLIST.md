# Alilnvest-Codal 1.10.0 — چک‌لیست انتشار

## بررسی‌شده

- [x] نسخه در `pyproject.toml`، `_version.py` و README هماهنگ است.
- [x] تست‌ها آفلاین و با اجراکنندهٔ جایگزین pytest پاس شدند.
- [x] `compileall` پاس شد.

## لازم پیش از انتشار

- [ ] `python -m pytest -q`
- [ ] `ruff check src tests scripts`
- [ ] `python scripts/live_smoke.py فولاد` و یک بار با نمادی از فرابورس
- [ ] `python scripts/mcp_smoke.py` (هر شش ابزار، بدون سرویس هوش مصنوعی)
- [ ] `python -m build` و `twine check dist/*`
- [ ] انتشار آزمایشی در TestPyPI و نصب در محیط تمیز
- [ ] انتشار در PyPI و ساخت tag `v1.10.0`

## دستورات

```bash
python -m pip install -e '.[test,quality,mcp]' build twine
python -m pytest -q
ruff check src tests scripts
mypy src/alilnvest_codal/funds.py src/alilnvest_codal/models.py
python scripts/live_smoke.py
rm -rf dist build
python -m build
twine check dist/*
```
