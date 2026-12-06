# Alilnvest-Codal

<p align="center">
  <strong>کتابخانه پایتون برای دریافت و پردازش اطلاعات کدال ایران</strong>
</p>

<p align="center">
  <a href="https://pypi.org/project/Alilnvest-Codal/">
    <img src="https://img.shields.io/pypi/v/Alilnvest-Codal?label=PyPI&color=blue" alt="PyPI Version">
  </a>
  <a href="https://pypi.org/project/Alilnvest-Codal/">
    <img src="https://img.shields.io/pypi/pyversions/Alilnvest-Codal" alt="Python Versions">
  </a>
  <a href="https://github.com/Alilnvest/Alilnvest-Codal">
    <img src="https://img.shields.io/badge/GitHub-Repository-black?logo=github" alt="GitHub Repository">
  </a>
  <img src="https://img.shields.io/badge/Version-1.9.0-green" alt="Version 1.9.0">
  <img src="https://img.shields.io/badge/Market-Iranian%20Capital%20Market-green" alt="Iranian Capital Market">
  <img src="https://img.shields.io/badge/Data-Codal-orange" alt="Codal">
  <img src="https://img.shields.io/badge/License-MIT-lightgrey" alt="MIT License">
</p>

---

## حمایت از توسعه پروژه

اگر این کتابخانه برای شما مفید است، می‌توانید با حمایت مالی به ادامه توسعه، نگهداری و اضافه‌شدن قابلیت‌های جدید کمک کنید. حمایت شما به بهبود ابزارهای داده کدال و توسعه قابلیت‌های جدید برای جامعه Python کمک می‌کند.

<p align="center">
  <a href="https://github.com/Alilnvest/Alilnvest-Codal">
    <img src="https://img.shields.io/badge/GitHub-%D9%85%D8%B4%D8%A7%D9%87%D8%AF%D9%87%20%D9%85%D8%AE%D8%B2%D9%86-181717?logo=github&logoColor=white" alt="مشاهده مخزن GitHub">
  </a>
  <a href="https://pypi.org/project/Alilnvest-Codal/">
    <img src="https://img.shields.io/badge/PyPI-%D9%86%D8%B5%D8%A8%20%D9%BE%DA%A9%DB%8C%D8%AC-3775A9?logo=pypi&logoColor=white" alt="نصب از PyPI">
  </a>
  <a href="https://daramet.com/Alilnvest">
    <img src="https://img.shields.io/badge/%D8%AD%D9%85%D8%A7%DB%8C%D8%AA%20%D8%A7%D8%B2%20%D8%AA%D9%88%D8%B3%D8%B9%D9%87-Alilnvest-159e89" alt="حمایت از توسعه Alilnvest">
  </a>
</p>

<p align="center">
  <a href="https://daramet.com/Alilnvest">
    <img src="https://raw.githubusercontent.com/Alilnvest/Alilnvest-Codal/main/assets/donation.svg" alt="حمایت مالی از توسعه Alilnvest" width="920">
  </a>
</p>

<p align="center">
  <strong>لینک حمایت مالی:</strong>
  <a href="https://daramet.com/Alilnvest">https://daramet.com/Alilnvest</a>
</p>

## معرفی

**Alilnvest-Codal** یک کتابخانه پایتون برای جست‌وجو، دریافت و پردازش اطلاعیه‌ها و صورت‌های مالی منتشرشده در سامانه کدال ایران است.

این کتابخانه برای توسعه‌دهندگان پایتون، تحلیلگران بنیادی، ربات‌های بورسی و سامانه‌های پردازش اطلاعات مالی طراحی شده است.

با استفاده از این کتابخانه می‌توانید اطلاعیه‌های کدال را جست‌وجو کنید، صورت‌های مالی شرکت‌ها را دریافت کنید، گزارش‌های تاریخی را بررسی کنید و داده‌ها را برای تحلیل‌های بعدی آماده کنید.

## قابلیت‌ها

- دریافت صورت سود و زیان
- دریافت ترازنامه یا صورت وضعیت مالی
- دریافت صورت جریان وجوه نقد
- دریافت صورت تغییرات حقوق مالکانه
- دریافت صورت سود و زیان جامع
- دریافت گزارش فعالیت ماهانه و جدول‌های موضوعی آن
- دریافت پورتفوی سرمایه‌گذاری شرکت‌ها و صندوق‌ها
- دریافت فهرست شرکت‌های فرعی و وابسته و اعضای هیئت‌مدیره از پیوست‌های اطلاعیه
- دریافت متن نظر حسابرس و snapshot چند صورت مالی
- جست‌وجوی اطلاعیه‌های منتشرشده در کدال
- دریافت گزارش‌ها بر اساس بازه زمانی
- پشتیبانی از تاریخ شمسی جلالی
- مدیریت درخواست‌های شبکه
- تلاش مجدد برای درخواست‌های ناموفق
- مدیریت خطاهای شبکه و محدودیت نرخ درخواست
- پشتیبانی از cache برای کاهش درخواست‌های تکراری
- دریافت داده‌های ساختاریافته برای تحلیل‌های مالی
- پشتیبانی از قابلیت‌های async به‌صورت اختیاری

## نصب

برای نصب آخرین نسخه از PyPI:

```bash
python -m pip install --upgrade Alilnvest-Codal
```

برای نصب قابلیت‌های اختیاری Async:

```bash
python -m pip install "Alilnvest-Codal[async]"
```

### نصب نسخه‌ی در حال توسعه از مخزن

```bash
git clone https://github.com/Alilnvest/Alilnvest-Codal.git
cd Alilnvest-Codal
python -m pip install -e ".[test]"
python -m pytest -q
```

برای قابلیت‌های Async همراه با ابزار تست، از `python -m pip install -e ".[async,test]"` استفاده کنید. تست‌های واحد باید بدون ارسال درخواست زنده به کدال اجرا شوند.

## پیش‌نیازها

- Python نسخه 3.10 یا بالاتر
- دسترسی اینترنت برای دریافت اطلاعات کدال
- نصب وابستگی‌ها از طریق PyPI

## شروع سریع

پس از نصب، کتابخانه را وارد برنامه کنید:

```python
import alilnvest_codal as cp
```

### دریافت صورت سود و زیان

```python
import alilnvest_codal as cp

reports = cp.income_statement(
    "فولاد",
    max_reports=5,
)

for report in reports:
    print(report)
```

### دریافت ترازنامه

```python
import alilnvest_codal as cp

reports = cp.balance_sheet(
    "فولاد",
    max_reports=5,
)

for report in reports:
    print(report)
```

### دریافت صورت جریان وجوه نقد

```python
import alilnvest_codal as cp

reports = cp.cash_flow_statement(
    "فولاد",
    max_reports=5,
)

for report in reports:
    print(report)
```

### دریافت صورت‌های تکمیلی

```python
import alilnvest_codal as cp

equity = cp.equity_changes_statement("فولاد", max_reports=1)
comprehensive = cp.comprehensive_income_statement("فولاد", max_reports=1)

for report in equity + comprehensive:
    print(report.title, report.period_end, report.statement_kind)
    print(report.row_code_df)
```

در نسخه 1.9.0 مقدار `statement_kind` برای این دو API به‌ترتیب `equity` و `comprehensive` است. برای سه صورت اصلی، مقادیر آن `income`، `balance` و `cashflow` هستند. نوع شیت برگشتی با API درخواست‌شده اعتبارسنجی می‌شود.

### جست‌وجوی اطلاعیه‌های کدال

```python
import alilnvest_codal as cp

letters = cp.search_letters(
    "فولاد",
    max_pages=1,
)

for letter in letters:
    print(letter)
```

### دریافت نمای کلی اطلاعات مالی شرکت

```python
import alilnvest_codal as cp

snapshot = cp.financial_snapshot("فولاد")

print(snapshot)
```

### گزارش فعالیت ماهانه

```python
import alilnvest_codal as cp

# اطلاعیه‌ها به صورت Letter تایپ‌شده
letters = cp.list_monthly_letters("شپنا", max_reports=10)
latest = cp.latest_monthly_letter("شپنا")
tir = cp.find_monthly_letter("شپنا", "1405/04")  # دوره شمسی

# گزارش یک دوره یا یک tracing number معین؛ جدول‌ها بر اساس موضوع گروه‌بندی می‌شوند
activity = cp.get_monthly_activity("شپنا", tracing_no=tir.tracing_no)
print(activity["meta"])
print({topic: len(frames) for topic, frames in activity["tables"].items()})

# میان‌بر برای جدول‌های پرکاربرد
sales = cp.get_monthly_production_sales("شپنا", tracing_no=tir.tracing_no)
materials = cp.get_monthly_materials("شپنا", tracing_no=tir.tracing_no)

# API قبلی برای دریافت چند گزارش ساختاریافته نیز حفظ شده است
reports = cp.monthly_activity("شپنا", max_reports=5)
```

`list_monthly_letters` و `find_monthly_letter` برای فهرست یا انتخاب اطلاعیه هستند؛ برخی اطلاعیه‌ها فقط PDF یا HTML دارند و بنابراین در توابعی که datasource ساختاریافته می‌خواهند، جدول قابل استخراج ندارند.

## فهرست انواع گزارش و APIها

| نوع گزارش | تابع | خروجی معمول | نکته |
|---|---|---|---|
| صورت سود و زیان | `income_statement(symbol, ...)` | فهرستی از `FinancialReport` | شیت تلفیقی/غیرتلفیقی بر اساس عنوان انتخاب می‌شود |
| ترازنامه / صورت وضعیت مالی | `balance_sheet(symbol, ...)` | فهرستی از `FinancialReport` | برای شرکت‌ها و ناشران |
| جریان وجوه نقد | `cash_flow_statement(symbol, ...)` | فهرستی از `FinancialReport` | شیت ناسازگار یا fallback پذیرفته نمی‌شود |
| تغییرات حقوق مالکانه | `equity_changes_statement(symbol, ...)` | فهرستی از `FinancialReport` | `statement_kind="equity"` |
| سود و زیان جامع | `comprehensive_income_statement(symbol, ...)` | فهرستی از `FinancialReport` | `statement_kind="comprehensive"` |
| فعالیت ماهانه (ساختاریافته) | `monthly_activity(symbol, ...)` | فهرستی از `FinancialReport` | جدول‌ها در propertyِ `tables` نیز در دسترس‌اند |
| اطلاعیه‌های فعالیت ماهانه | `list_monthly_letters`, `find_monthly_letter`, `latest_monthly_letter` | `Letter` | برای جست‌وجو و انتخاب اطلاعیه، حتی اگر جدول نداشته باشد |
| جدول‌های گزارش ماهانه | `get_monthly_activity` | دیکشنری شامل `meta`, `tables`, `all_frames` | جدول‌ها بر اساس موضوع گروه‌بندی می‌شوند |
| تولید و فروش ماهانه | `get_monthly_production_sales` | `pandas.DataFrame` | نخستین جدول تولید/فروش مناسب را می‌دهد |
| مواد اولیه ماهانه | `get_monthly_materials` | `pandas.DataFrame` | اگر جدول مواد نباشد `CodalError` می‌دهد |
| پورتفوی شرکت | `fund_portfolio(symbol, ...)` | فهرستی از `PortfolioReport` | خالی‌بودن برای شرکتی که افشا ندارد طبیعی است |
| شرکت‌های فرعی | `subsidiary_companies(symbol, ...)` | فهرستی از `PortfolioReport` | از شیتِ دقیق در پیوست اکسل اطلاعیه |
| شرکت‌های وابسته | `affiliated_companies(symbol, ...)` | فهرستی از `PortfolioReport` | از شیتِ دقیق در پیوست اکسل اطلاعیه |
| اعضای هیئت‌مدیره | `board_members(symbol, ...)` | فهرستی از `PortfolioReport` | از شیتِ دقیق در پیوست اکسل اطلاعیه |
| متن نظر حسابرس | `auditor_opinion_text(symbol, ...)` | نتیجه‌های متنی با شماره پیگیری و منبع | از datasource یا HTML اطلاعیه |
| نمای کلی مالی | `financial_snapshot(symbol, ...)` | `FinancialSnapshot` | چند صورت را ترکیب می‌کند؛ مالکیت اختیاری است |
| صورت‌های صندوق | `fund_income_statement`, `fund_net_assets`, `fund_net_assets_activity`, `fund_cash_flow_statement` | فهرستی از `FinancialReport` | فقط برای صندوق سرمایه‌گذاری؛ شیت از منوی همان اطلاعیه انتخاب می‌شود |

توابع `latest_income`، `latest_balance_sheet` و `latest_cash_flow` میان‌برهایی هستند که یک گزارش از نوع مربوط را برمی‌گردانند. APIهای پورتفوی و صورت‌های اختصاصی صندوق با گزارش‌های شرکت‌های صنعتی یکی نیستند.

### نمونه گزارش‌های مالکیت و اعضای هیئت‌مدیره

```python
import alilnvest_codal as cp

subsidiaries = cp.subsidiary_companies("فولاد", max_reports=1, max_scan=8)
affiliates = cp.affiliated_companies("فولاد", max_reports=1, max_scan=8)
board = cp.board_members("فولاد", max_reports=1, max_scan=8)

for report in subsidiaries + affiliates + board:
    print(report.title, report.tracing_no, report.grid_df.shape)
```

`max_reports` تعداد نتیجه‌ها و `max_scan` سقف تعداد پیوست‌های اکسلِ بررسی‌شده برای یافتن شیت را محدود می‌کند. اگر در بازه‌ی جست‌وجو افشایی وجود نداشته باشد، فهرست خالی می‌تواند نتیجه‌ی معتبر باشد.

### نمونه گزارش صندوق سرمایه‌گذاری

```python
import alilnvest_codal as cp

# نماد باید متعلق به صندوق سرمایه‌گذاری باشد.
reports = cp.fund_net_assets("یک صندوق", max_reports=1)
```

کتابخانه صورت جریان نقد صندوق را با «فعالیت خالص دارایی‌ها» جایگزین نمی‌کند؛ اگر شیت جریان نقد در منوی اطلاعیه نباشد، آن شیت در دسترس نیست و با صورت دیگری جایگزین نمی‌شود.

## ساختار خروجی گزارش

توابع صورت‌های مالی فهرستی از `FinancialReport` برمی‌گردانند. فیلدهای پرکاربرد شامل `tracing_no`، `title`، `period_end_to_date`، `period_end` (نام مستعار سازگار)، `statement_kind`، `sheet_id`، `sheet_alias` و `row_code_df` هستند. `tables` جدول‌های datasource را به‌صورت DataFrameهای نام‌گذاری‌شده در دسترس می‌گذارد؛ این property برای گزارش ماهانه نیز قابل استفاده است. فیلدهای اصلی و ساختار `row_code_df` حفظ شده‌اند.

```python
report = cp.income_statement("فولاد", max_reports=1)[0]
print(report.tracing_no, report.period_end, report.statement_kind)
print(report.row_code_df)
report.to_csv("income.csv")
report.to_excel("income.xlsx")
report.to_json("income.json")
```

توابع شرکت‌های فرعی، وابسته و اعضای هیئت‌مدیره `PortfolioReport` برمی‌گردانند؛ جدول آن‌ها در `grid_df` است. اگر هیچ گزارش منطبق با نماد یا بازه پیدا نشود، بسیاری از توابع فهرست خالی می‌دهند؛ این با خطای شبکه یا خطای پردازش یکی نیست.

## دریافت گزارش بر اساس بازه زمانی

تاریخ‌ها باید با قالب شمسی زیر مشخص شوند:

```text
YYYY/MM/DD
```

مثال:

```python
import alilnvest_codal as cp

reports = cp.income_statement(
    "فولاد",
    from_date="1403/01/01",
    to_date="1403/12/30",
    max_reports=20,
)

for report in reports:
    print(report)
```

### پارامترهای تاریخ

| پارامتر | توضیحات |
|---|---|
| `from_date` | تاریخ شروع دریافت اطلاعات |
| `to_date` | تاریخ پایان دریافت اطلاعات |
| `max_reports` | حداکثر تعداد گزارش‌های درخواستی |

برای دریافت دقیق اطلاعات تاریخی، پیشنهاد می‌شود هر دو پارامتر `from_date` و `to_date` مشخص شوند.

## تنظیم درخواست‌ها

برای کنترل نحوه ارسال درخواست‌ها به کدال می‌توانید از تابع `configure()` استفاده کنید:

```python
import alilnvest_codal as cp

cp.configure(
    min_delay=2.0,
    max_delay=3.5,
    max_retries=2,
    symbol_min_delay=15.0,
    symbol_max_delay=20.0,
)
```

### پارامترهای تنظیمات

| پارامتر | توضیحات |
|---|---|
| `min_delay` | حداقل فاصله بین درخواست‌ها |
| `max_delay` | حداکثر فاصله بین درخواست‌ها |
| `max_retries` | تعداد تلاش مجدد در صورت خطای موقت |
| `symbol_min_delay` | حداقل فاصله هنگام تغییر نماد |
| `symbol_max_delay` | حداکثر فاصله هنگام تغییر نماد |

### حالت محافظه‌کارانه

برای اجرای طولانی‌مدت می‌توانید از تنظیمات محافظه‌کارانه استفاده کنید:

```python
import alilnvest_codal as cp

cp.safe_mode()
```

### حالت سریع

برای اجرای سبک و تعاملی:

```python
import alilnvest_codal as cp

cp.fast_mode()
```

> رعایت فاصله زمانی و مدیریت درخواست‌ها فشار روی سرویس کدال را کاهش می‌دهد، اما هیچ تنظیمی تضمین نمی‌کند که IP یا دسترسی کاربر هرگز محدود نشود.

## مدیریت محدودیت درخواست‌ها

کتابخانه برای مدیریت بهتر شرایط شبکه از سازوکارهای زیر استفاده می‌کند:

- رعایت مقدار `Retry-After` در پاسخ سرور
- تلاش مجدد برای خطاهای موقت
- استفاده از backoff
- مدیریت خطاهای HTTP 429
- Circuit Breaker برای شکست‌های متوالی
- توقف درخواست‌های بعدی پس از تشخیص محدودیت شدید

برای اجرای چند پردازه یا چند سرویس روی یک IP، استفاده از صف درخواست مرکزی و مدیریت نرخ مشترک توصیه می‌شود.

## مدیریت Cache

کتابخانه برای کاهش درخواست‌های تکراری از سیستم cache استفاده می‌کند.

مزایای استفاده از cache:

- کاهش درخواست‌های تکراری به کدال
- استفاده مجدد از داده‌های دریافت‌شده
- کاهش مصرف منابع شبکه
- مناسب برای پردازش داده‌های تاریخی
- کاهش احتمال دریافت چندباره داده‌های یکسان

### پاک‌کردن Cache

```python
import alilnvest_codal as cp

cp.clear_cache()
```

### تنظیمات محیطی Cache

در صورت نیاز می‌توانید تنظیمات را از طریق متغیرهای محیطی مشخص کنید:

```bash
export CODAL_CACHE_DIR=~/bourse_reports/codal_cache
export CODAL_TIMEOUT=45
export CODAL_MAX_RETRIES=3
export CODAL_LOG_LEVEL=INFO
```

در ویندوز:

```powershell
$env:CODAL_CACHE_DIR="$HOME\bourse_reports\codal_cache"
$env:CODAL_TIMEOUT="45"
$env:CODAL_MAX_RETRIES="3"
$env:CODAL_LOG_LEVEL="INFO"
```

## مدیریت خطاها

کتابخانه برای خطاهای رایج، استثناهای ساختاریافته ارائه می‌کند:

```python
import alilnvest_codal as cp

try:
    reports = cp.income_statement(
        "نماد_نامعتبر",
    )

except cp.SymbolNotFoundError as exc:
    print("نماد پیدا نشد:", exc.symbol)

except cp.RateLimitError as exc:
    print("محدودیت درخواست:", exc.retry_after)

except cp.NetworkError as exc:
    print("خطای شبکه:", exc.status_code)
```

### خطاهای قابل مدیریت

| نوع خطا | توضیحات |
|---|---|
| `SymbolNotFoundError` | نماد یا اطلاعیه موردنظر پیدا نشده است |
| `RateLimitError` | سرویس کدال محدودیت نرخ درخواست اعمال کرده است |
| `NetworkError` | خطا در ارتباط با سرویس یا پاسخ HTTP |
| `DataSourceError` | داده دریافت شده اما قابل پردازش نیست |
| `ExcelParseError` | فایل یا جدول Excel قابل پردازش نیست |

## استفاده از API غیرهم‌زمان

برای استفاده از قابلیت‌های Async، ابتدا وابستگی اختیاری را نصب کنید:

```bash
python -m pip install "Alilnvest-Codal[async]"
```

سپس:

```python
import asyncio

from alilnvest_codal import async_income_statement


async def main():
    reports = await async_income_statement(
        "فولاد",
        max_reports=5,
    )

    for report in reports:
        print(report)


asyncio.run(main())
```

## خروجی گرفتن از گزارش‌ها

گزارش‌های مالی را می‌توان در قالب‌های مختلف ذخیره کرد:

```python
import alilnvest_codal as cp

reports = cp.income_statement(
    "فولاد",
    max_reports=1,
)

report = reports[0]

report.to_csv("income_statement.csv")
report.to_excel("income_statement.xlsx")
report.to_json("income_statement.json")
```

## کاربردها

Alilnvest-Codal می‌تواند در پروژه‌های مختلف استفاده شود:

1. توسعه سامانه‌های تحلیل بنیادی
2. ساخت ربات‌های اطلاع‌رسانی بازار سرمایه
3. جمع‌آوری تاریخچه صورت‌های مالی
4. پردازش و مقایسه گزارش‌های مالی دوره‌ای
5. توسعه داشبوردهای مالی
6. ساخت سیستم‌های آرشیو اطلاعات کدال
7. دریافت و پردازش خودکار اطلاعیه‌ها
8. تولید گزارش‌های ساختاریافته برای سامانه‌های داخلی

## اتصال به ربات‌ها و سامانه‌های اطلاع‌رسانی

این کتابخانه می‌تواند در کنار برنامه‌های مستقل برای ارسال گزارش‌های مالی و اطلاعیه‌ها به پیام‌رسان‌ها استفاده شود.

نمونه کاربردها:

- ربات اطلاع‌رسانی بله
- ربات تلگرام
- سامانه گزارش‌دهی مالی
- داشبورد تحلیل بنیادی
- نرم‌افزارهای مدیریت اطلاعات بورسی

اطلاعات ورود، توکن ربات‌ها و کلیدهای خصوصی باید در برنامه اصلی نگهداری شوند و نباید داخل کد کتابخانه یا مخزن عمومی قرار بگیرند.

## اطلاعات فنی پروژه

| مشخصات | مقدار |
|---|---|
| نسخه | `1.9.0` |
| نام پروژه | Alilnvest-Codal |
| نام پکیج PyPI | `Alilnvest-Codal` |
| نام ماژول پایتون | `alilnvest_codal` |
| زبان برنامه‌نویسی | Python |
| حداقل نسخه Python | 3.10 |
| منبع اطلاعات | سامانه کدال ایران |
| نوع پروژه | کتابخانه دریافت و پردازش داده |
| مجوز | MIT |
| برند توسعه‌دهنده | Alilnvest |

## لینک‌های رسمی

- [نصب و دریافت آخرین نسخه از PyPI](https://pypi.org/project/Alilnvest-Codal/)
- [مشاهده مخزن GitHub و کد منبع](https://github.com/Alilnvest/Alilnvest-Codal)
- [گزارش مشکلات و پیشنهادها](https://github.com/Alilnvest/Alilnvest-Codal/issues)
- [حمایت مالی از توسعه پروژه](https://daramet.com/Alilnvest)
- [کانال رسمی بله](https://ble.ir/Alilnvest)
- [کانال رسمی تلگرام](https://t.me/Alilnvest)

## برند پروژه

- نام رسمی کتابخانه: **Alilnvest-Codal**
- نام برند: **Alilnvest**
- نام پیشنهادی خروجی گزارش‌ها: **Alilnvest Codal Report**

## مشارکت در پروژه

برای گزارش خطا، پیشنهاد قابلیت جدید یا مشارکت در توسعه پروژه:

1. یک Issue در GitHub ایجاد کنید.
2. مشکل یا پیشنهاد خود را با جزئیات توضیح دهید.
3. در صورت امکان، نمونه کد و پیام خطا را اضافه کنید.
4. برای تغییرات بزرگ، ابتدا یک Pull Request ایجاد کنید.

## مجوز

این پروژه تحت مجوز MIT منتشر شده است.

برای اطلاع از شرایط دقیق استفاده، بازنشر و تغییرات، فایل [LICENSE](LICENSE) موجود در مخزن را مطالعه کنید.

## سلب مسئولیت

Alilnvest-Codal ابزاری برای دریافت و پردازش اطلاعات منتشرشده در سامانه کدال است و به‌تنهایی توصیه سرمایه‌گذاری محسوب نمی‌شود.

دقت و دسترس‌پذیری اطلاعات به داده‌های منتشرشده و وضعیت سرویس کدال وابسته است. کاربران باید پیش از استفاده عملیاتی، صحت داده‌ها و محدودیت‌های دسترسی را بررسی کنند.

---

<p align="center">
  <a href="https://github.com/Alilnvest/Alilnvest-Codal">
    <img src="https://img.shields.io/badge/GitHub-%D9%85%D8%B4%D8%A7%D9%87%D8%AF%D9%87%20%D9%85%D8%AE%D8%B2%D9%86-181717?logo=github&logoColor=white" alt="مشاهده مخزن GitHub">
  </a>
  <a href="https://pypi.org/project/Alilnvest-Codal/">
    <img src="https://img.shields.io/badge/PyPI-%D9%86%D8%B5%D8%A8%20%D9%BE%DA%A9%DB%8C%D8%AC-3775A9?logo=pypi&logoColor=white" alt="نصب از PyPI">
  </a>
  <a href="https://daramet.com/Alilnvest">
    <img src="https://img.shields.io/badge/%D8%AD%D9%85%D8%A7%DB%8C%D8%AA%20%D8%A7%D8%B2%20%D8%AA%D9%88%D8%B3%D8%B9%D9%87-Alilnvest-159e89" alt="حمایت از توسعه Alilnvest">
  </a>
</p>

<p align="center">
  <a href="https://daramet.com/Alilnvest">
    <img src="https://raw.githubusercontent.com/Alilnvest/Alilnvest-Codal/main/assets/donation.svg" alt="حمایت از Alilnvest" width="920">
  </a>
</p>

<p align="center">
  <a href="https://daramet.com/Alilnvest">https://daramet.com/Alilnvest</a>
</p>

---

<p align="center">
  <strong>Alilnvest-Codal</strong>
  <br>
  کتابخانه پایتون برای داده‌های مالی و اطلاعیه‌های کدال ایران
  <br>
  منابع الهام و ایده‌پردازی

ایده‌پردازی و توسعه قابلیت‌های Alilnvest-Codal با مطالعه و بررسی کتابخانه‌ها، ابزارها و پروژه‌های مختلف مرتبط با سامانه کدال انجام شده است.

در طراحی این کتابخانه تلاش شده است از ایده‌ها، تجربیات و راهکارهای موجود در سایر کتابخانه‌های کدالی الهام گرفته شود و با توسعه و یکپارچه‌سازی قابلیت‌های کاربردی، ابزار مستقلی برای دریافت، پردازش و تحلیل اطلاعات مالی بازار سرمایه ایران ارائه شود.

از تمامی توسعه‌دهندگان و افرادی که با ساخت و انتشار کتابخانه‌ها و ابزارهای مرتبط با کدال، به رشد این حوزه کمک کرده‌اند، قدردانی می‌کنیم.

با سپاس از جامعه توسعه‌دهندگان کتابخانه‌های کدال.
</p>
