# Alilnvest-Codal

<p align="center">
  <strong>کتابخانهٔ پایتون برای جست‌وجو، دریافت و پردازش اطلاعیه‌ها و گزارش‌های کدال ایران</strong>
</p>

<p align="center">
  <a href="https://pypi.org/project/Alilnvest-Codal/"><img src="https://img.shields.io/pypi/v/Alilnvest-Codal?label=PyPI&color=blue" alt="نسخه در PyPI"></a>
  <a href="https://pypi.org/project/Alilnvest-Codal/"><img src="https://img.shields.io/pypi/pyversions/Alilnvest-Codal" alt="نسخه‌های پشتیبانی‌شده Python"></a>
  <a href="https://github.com/Alilnvest/Alinvest-Codal"><img src="https://img.shields.io/badge/GitHub-Repository-black?logo=github" alt="مخزن GitHub"></a>
  <img src="https://img.shields.io/badge/Version-1.10.0-green" alt="نسخه 1.10.0">
  <img src="https://img.shields.io/badge/Data-Codal-orange" alt="منبع داده: کدال">
  <img src="https://img.shields.io/badge/License-MIT-lightgrey" alt="مجوز MIT">
</p>

---

## معرفی

**Alilnvest-Codal** یک کتابخانهٔ پایتون برای جست‌وجو و دریافت اطلاعیه‌ها و داده‌های ساختاریافتهٔ منتشرشده در سامانهٔ کدال است. کتابخانه گزارش‌های مالی شرکت‌ها، فعالیت ماهانه، اطلاعات تکمیلی اطلاعیه‌ها و گزارش‌های ویژهٔ صندوق‌های سرمایه‌گذاری را در قالب‌هایی قابل استفاده در برنامه‌های پایتون ارائه می‌کند.

این کتابخانه برای تحلیل‌گران، توسعه‌دهندگان ابزارهای مالی، سامانه‌های آرشیو و ربات‌های اطلاع‌رسانی قابل استفاده است. داده‌ها از کدال دریافت می‌شوند؛ بنابراین شکل و دسترس‌پذیری هر گزارش به اطلاعیهٔ منتشرشده و پاسخ سامانه وابسته است.

## قابلیت‌ها

- جست‌وجوی اطلاعیه‌ها بر اساس نماد و بازهٔ زمانی شمسی
- یافتن مستقیم گزارش سالانه با نماد و تاریخ دقیق پایان سال مالی
- دریافت صورت سود و زیان، ترازنامه و صورت جریان وجوه نقد
- دریافت صورت تغییرات حقوق مالکانه و صورت سود و زیان جامع
- دریافت گزارش فعالیت ماهانه و جدول‌های آن
- دریافت شرکت‌های فرعی و وابسته و اعضای هیئت‌مدیره از پیوست اطلاعیه‌ها
- دریافت متن نظر حسابرس و ساخت snapshot از چند صورت مالی
- دریافت صورت‌های اختصاصی صندوق با انتخاب شیت از منوی همان اطلاعیه
- نگهداری دادهٔ ساختاریافته در `FinancialReport` و `PortfolioReport`
- پشتیبانی از cache، کنترل فاصلهٔ درخواست‌ها، retry و مدیریت محدودیت نرخ
- APIهای async اختیاری برای صورت سود و زیان و ترازنامه
- خروجی گرفتن از DataFrameها در CSV، Excel و JSON

## نصب

برای نصب از PyPI:

```bash
python -m pip install --upgrade Alilnvest-Codal
```

برای نصب قابلیت‌های async:

```bash
python -m pip install "Alilnvest-Codal[async]"
```

### افزونهٔ اختیاری MCP

برای اتصال ابزارهای فقط‌خواندنی کدال به برنامه‌های سازگار با MCP، افزونه را جداگانه نصب کنید. نصب معمول کتابخانه همچنان بدون وابستگی MCP انجام می‌شود و Python 3.10 به بالا پشتیبانی می‌شود:

```bash
python -m pip install "Alilnvest-Codal[mcp]"
alilnvest-codal-mcp
```

سرور به‌صورت محلی و از طریق `stdio` اجرا می‌شود و به‌طور پیش‌فرض هیچ پورت شبکه‌ای باز نمی‌کند. ابزارهای `find_companies`، `financial_years`، `search_notices`، `annual_report`، `financial_statement` و `monthly_activity` مستقیماً APIهای عمومی همین کتابخانه را فراخوانی می‌کنند؛ هیچ ابزار تغییردهندهٔ داده‌ای ارائه نمی‌شود. تعداد نتایج و ردیف‌ها محدود است تا پاسخ برای مدل قابل‌کنترل بماند؛ جست‌وجوی اطلاعیه حداکثر ۲۵ نتیجه، دریافت صورت مالی حداکثر ۵ گزارش، و جدول‌ها حداکثر ۱۰۰ ردیف دارند. اگر پاسخ از ۳۰٬۰۰۰ نویسه بیشتر شود، ردیف‌ها کوتاه می‌شوند و `truncated` برابر `true` است. دادهٔ خام کامل Codal به پاسخ MCP افزوده نمی‌شود.

نمونهٔ پیکربندی برای کلاینت MCP محلی:

```json
{
  "mcpServers": {
    "alilnvest-codal": {
      "command": "alilnvest-codal-mcp",
      "args": []
    }
  }
}
```

در صورت اجرا بدون نصب extra، پیام راهنما برای نصب `Alilnvest-Codal[mcp]` نمایش داده می‌شود. برای نصب از سورس نیز می‌توان از `python -m pip install -e ".[mcp]"` استفاده کرد.

### نصب از سورس و اجرای تست‌ها

```bash
git clone https://github.com/Alilnvest/Alinvest-Codal.git
cd Alinvest-Codal
python -m pip install -e ".[test]"
python -m pytest -q
```

تست‌های واحد برای اجرا به اتصال زنده به کدال نیاز ندارند. برای نصب هم‌زمان ابزار تست و قابلیت async:

```bash
python -m pip install -e ".[async,test]"
```

برای آزمون زنده روی کدال (نیازمند اینترنت)، از پوشهٔ سورس اجرا کنید. اسکریپت دوم به `.[mcp]` نیاز دارد، اما به سرویس هوش مصنوعی یا کلید API نیاز ندارد:

```bash
python scripts/live_smoke.py فولاد
python scripts/mcp_smoke.py فولاد
```

## شروع سریع

```python
import alilnvest_codal as cp

reports = cp.income_statement("فولاد", max_reports=1)

if reports:
    report = reports[0]
    print("عنوان:", report.title)
    print("شماره پیگیری:", report.tracing_no)
    print("پایان دوره:", report.period_end)
    print("نوع صورت:", report.statement_kind)
    print(report.row_code_df)
```

توابع گزارش مالی معمولاً فهرستی از گزارش‌ها می‌دهند. با `max_reports` می‌توان تعداد گزارش‌های درخواستی را محدود کرد؛ برای آزمون اولیه یا دریافت آخرین گزارش، مقدار `1` مناسب است.

## انواع گزارش

### صورت‌های مالی شرکت‌ها

```python
import alilnvest_codal as cp

income = cp.income_statement("فولاد", max_reports=3)
balance = cp.balance_sheet("فولاد", max_reports=3)
cash_flow = cp.cash_flow_statement("فولاد", max_reports=3)
equity = cp.equity_changes_statement("فولاد", max_reports=3)
comprehensive = cp.comprehensive_income_statement("فولاد", max_reports=3)
```

برای جست‌وجوی صورت‌های مالی منتشرشده برای شرکت‌های فرعی نیز این گزینه را فعال کنید. هر صورت جداگانه برمی‌گردد و با صورت شرکت اصلی ادغام نمی‌شود:

```python
subsidiary_reports = cp.income_statement(
    "بموتو",
    from_date="1404/01/01",
    max_reports=5,
    include_subsidiaries=True,
)
```

مقدار پیش‌فرض `include_subsidiaries=False` است تا گزارش‌های ناشران فرعی ناخواسته با گزارش‌های شرکت اصلی ترکیب نشوند.

برچسب `statement_kind` در نسخهٔ 1.9.2 برای این توابع به‌ترتیب چنین است:

- `income_statement` ← `income`
- `balance_sheet` ← `balance`
- `cash_flow_statement` ← `cashflow`
- `equity_changes_statement` ← `equity`
- `comprehensive_income_statement` ← `comprehensive`

انتخاب شیت تلفیقی یا غیرتلفیقی با توجه به عنوان اطلاعیه انجام می‌شود. نوع شیت برگشتی نیز اعتبارسنجی می‌شود تا شیتِ نامتناسب، مثلاً ترازنامه به‌جای جریان نقد، به‌عنوان گزارش صحیح برنگردد.

اگر اطلاعیهٔ جدیدتر datasource نداشته باشد یا خطای شبکه بدهد و گزارش قدیمی‌تری برگردد، کتابخانه `NewerReportSkippedWarning` صادر می‌کند. برای دریافت جزئیات ماشینی همهٔ موارد ردشده، آرگومان `skipped` را بدهید:

```python
import warnings
import alilnvest_codal as cp

skipped = []
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always", cp.NewerReportSkippedWarning)
    reports = cp.income_statement("بموتو", max_reports=5, skipped=skipped)

for warning in caught:
    details = warning.message
    print(details.symbol, details.skipped)

for item in skipped:
    print(item["tracing_no"], item["reason"], item["detail"])
```

عنوان‌های توضیحی مانند «توضیحات در خصوص صورت‌های مالی منتشرشده» به‌عنوان صورت مالی پذیرفته نمی‌شوند و برایشان datasource درخواست نمی‌شود.

### دریافت جدیدترین گزارش

برای دریافت یک گزارش، از میان‌برهای زیر استفاده کنید:

```python
latest_income = cp.latest_income("فولاد")
latest_balance = cp.latest_balance_sheet("فولاد")
latest_cash_flow = cp.latest_cash_flow("فولاد")
```

اگر گزارش مناسب پیدا نشود، تابع به‌جای دسترسی به عضو ناموجود، خطای معنادار کتابخانه را بالا می‌آورد.

### جست‌وجوی اطلاعیه‌ها

```python
letters = cp.search_letters(
    "فولاد",
    from_date="1404/01/01",
    to_date="1404/12/29",
    max_pages=1,
)

for letter in letters:
    print(letter.tracing_no, letter.title, letter.publish_date_time)
```

### پیدا کردن شرکت و پایان سال مالی

برای پیدا کردن نماد دقیق از روی بخشی از نام یا نماد، از `find_companies` استفاده کنید. تطبیق دقیق در اولویت است، سپس پیشوند نماد و بخشی از نام؛ شرکت‌های پذیرفته‌شده در هر رتبه زودتر نمایش داده می‌شوند.

```python
companies = cp.find_companies("فولاد", limit=5)
for company in companies:
    print(company.symbol, company.name, company.market, company.industry)

# None همهٔ نتایج منطبق را برمی‌گرداند.
all_matches = cp.find_companies("فولاد", limit=None)
```

هر نتیجه از نوع `Company` است و فیلدهای `symbol`، `name`، `market`، `company_type`، `industry` و `reporting_type` را دارد؛ کدهای خام کدال و دیکشنری اصلی پاسخ نیز برای پردازش‌های تخصصی در دسترس‌اند.

برای مشاهدهٔ تاریخ‌های پایان سال مالی که کدال برای یک نماد می‌شناسد و دریافت صورت مالی سالانهٔ متناظر:

```python
year_ends = cp.financial_years("فولاد")
print(year_ends)  # نمونه: ['1405/12/29', '1404/12/29']

annual = cp.find_annual_report("فولاد", "1404/12/29")
if annual is not None:
    print(annual.tracing_no, annual.period_end, annual.title)
    print(annual.row_code_df)

# انتخاب صریح صورت تلفیقی و وضعیت حسابرسی؛ شرکت‌های فرعی به‌طور پیش‌فرض وارد نمی‌شوند.
consolidated_annual = cp.find_annual_report(
    "فولاد", "1404/12/29", consolidated=True, audited=True,
)
```

`find_annual_report` فقط اطلاعیه‌های صورت مالی با طول دورهٔ ۱۲ماهه را جست‌وجو می‌کند و تاریخ پایان گزارش ساختاریافته را با `year_end` دقیقاً تطبیق می‌دهد؛ گزارش سالانهٔ هم‌دوره اما با تاریخ یا شرکت متفاوت برگردانده نمی‌شود. نتیجه یک `FinancialReport` است؛ اگر گزارش منطبق پیدا نشود، `None` برمی‌گردد. با `consolidated=True` یا `False` می‌توان نوع تلفیقی را صریح انتخاب کرد؛ مقدار پیش‌فرض هر دو نوع را می‌پذیرد و `include_subsidiaries=False` مانع ورود اطلاعیه‌های ناشران فرعی می‌شود. `audited` نیز اختیاری است. اطلاعات مرجع شرکت و صنعت با cache مشترک کتابخانه نگهداری می‌شوند؛ نرخ شبکه از سیاست پیش‌فرض و قابل‌تنظیم کتابخانه پیروی می‌کند و خطاهای HTTP، از جمله 429، از لایهٔ شبکه به فراخواننده منتقل می‌شوند.

## گزارش فعالیت ماهانه

کتابخانه چند سطح API برای پیدا کردن اطلاعیهٔ ماهانه و خواندن جدول‌های آن دارد.

### پیدا کردن اطلاعیهٔ ماهانه

```python
import alilnvest_codal as cp

# فهرست اطلاعیه‌های ماهانه، جدیدترین ابتدا
letters = cp.list_monthly_letters("شپنا", max_reports=10)

# جدیدترین اطلاعیهٔ ماهانه
latest = cp.latest_monthly_letter("شپنا")

# اطلاعیه‌ای که عنوانش دورهٔ شمسی را دارد
monthly_letter = cp.find_monthly_letter("شپنا", "1405/04")
print(monthly_letter.tracing_no, monthly_letter.title)
```

`find_monthly_letter` دوره را با قالبی مانند `1405/04` می‌گیرد. این توابع اطلاعیه را پیدا می‌کنند و `Letter` برمی‌گردانند؛ وجود اطلاعیه به‌تنهایی تضمین نمی‌کند که کدال برای آن datasource جدولی ارائه کرده باشد. بعضی اطلاعیه‌ها ممکن است فقط HTML یا PDF داشته باشند.

### خواندن جدول‌های یک گزارش ماهانه

```python
activity = cp.get_monthly_activity(
    "شپنا",
    tracing_no=monthly_letter.tracing_no,
)

print(activity["meta"])
for topic, frames in activity["tables"].items():
    print(topic, len(frames))

# عنوان جدول‌ها و DataFrameهای استخراج‌شده
for title, dataframe in activity["all_frames"].items():
    print(title, dataframe.shape)
```

خروجی `get_monthly_activity` یک دیکشنری با این کلیدهاست:

- `meta`: اطلاعات نماد، عنوان، شماره پیگیری، دوره، واحد و تاریخ اطلاعیه
- `tables`: فهرست DataFrameها که بر اساس موضوع‌هایی مانند تولید، فروش، مواد اولیه و انرژی دسته‌بندی شده‌اند
- `all_frames`: همهٔ جدول‌های استخراج‌شده، با عنوان جدول به‌عنوان کلید

اگر `tracing_no` ندهید، کتابخانه جدیدترین اطلاعیهٔ ماهانه را برای نماد پیدا می‌کند. اگر شماره پیگیری بدهید، همان اطلاعیه خوانده می‌شود و تعلق آن به نماد بررسی می‌شود.

### میان‌برهای جدول ماهانه

```python
# نخستین جدول مرتبط با تولید یا فروش
sales = cp.get_monthly_production_sales(
    "شپنا",
    tracing_no=monthly_letter.tracing_no,
)

# جدول مواد اولیه/مصرفی؛ اگر در گزارش نباشد CodalError بالا می‌آید
materials = cp.get_monthly_materials(
    "شپنا",
    tracing_no=monthly_letter.tracing_no,
)

print(sales.head())
print(materials.head())
```

### API سازگار برای دریافت چند گزارش ماهانه

```python
monthly_reports = cp.monthly_activity(
    "شپنا",
    from_date="1404/01/01",
    max_reports=5,
)

for report in monthly_reports:
    print(report.title, report.tracing_no, report.period_end)
    print(report.statement_kind)  # برای گزارش ماهانه معمولاً None است
    for table_name, dataframe in report.tables.items():
        print(table_name, dataframe.shape)
```

`monthly_activity` از مدل `FinancialReport` استفاده می‌کند و برای حفظ سازگاری با API گزارش‌ها، دادهٔ اصلی در `row_code_df` و جدول‌های datasource در `tables` در دسترس‌اند. `period_end` نام مستعار `period_end_to_date` است.

## گزارش‌های تکمیلی اطلاعیه‌ها

### شرکت‌های فرعی، وابسته و اعضای هیئت‌مدیره

این اطلاعات از شیت‌های دقیق در پیوست Excel اطلاعیه خوانده می‌شوند، نه از شیت‌های صورت مالی. تعداد پیوست‌های بررسی‌شده را با `max_scan` محدود کنید تا دانلودهای غیرضروری انجام نشود.

```python
subsidiaries = cp.subsidiary_companies(
    "فولاد", max_reports=1, max_scan=8
)
affiliates = cp.affiliated_companies(
    "فولاد", max_reports=1, max_scan=8
)
board = cp.board_members(
    "فولاد", max_reports=1, max_scan=8
)

for report in subsidiaries + affiliates + board:
    print(report.title, report.tracing_no, report.grid_df.shape)
```

اگر برای نماد یا بازهٔ مورد جست‌وجو گزارشی از این نوع منتشر نشده باشد، فهرست خالی می‌تواند نتیجهٔ طبیعی باشد. مقدار پیش‌فرض `max_scan` محدود است؛ برای جست‌وجوی بیشتر می‌توان آن را افزایش داد. مقدار `None` جست‌وجو را بدون سقف اسکن می‌کند و ممکن است پیوست‌های بیشتری دریافت کند.

### پورتفوی شرکت

```python
portfolio = cp.fund_portfolio(
    "فولاد",
    from_date="1404/01/01",
    max_reports=1,
)
```

نام تاریخی تابع `fund_portfolio` است؛ این تابع گزارش پورتفوی قابل‌اعمال بر نماد را می‌گیرد. خروجی خالی برای نمادی که چنین افشایی ندارد، به‌خودی‌خود نشانهٔ خرابی کتابخانه نیست.

### متن نظر حسابرس

```python
opinions = cp.auditor_opinion_text(
    "فولاد",
    from_date="1404/01/01",
    max_reports=1,
)

for opinion in opinions:
    print(opinion["tracing_no"], opinion["title"])
    print(opinion["period_end_to_date"])
    print(opinion["text"])
```

نتیجه می‌تواند شامل شماره پیگیری، عنوان، پایان دوره، متن و منبع استخراج باشد. بسته به اطلاعیه، متن از datasource یا HTML همان اطلاعیه خوانده می‌شود.

### نمای کلی مالی

```python
snapshot = cp.financial_snapshot(
    "فولاد",
    max_reports=1,
    include_ownership=False,
)

print(snapshot.title, snapshot.period_end_to_date)
print(snapshot.income_statement)
print(snapshot.balance_sheet)
print(snapshot.cash_flow)
```

`financial_snapshot` اطلاعات چند صورت را در قالب `FinancialSnapshot` کنار هم قرار می‌دهد. بخش اطلاعات مالکیت اختیاری است و با `include_ownership` کنترل می‌شود.

## گزارش‌های صندوق‌های سرمایه‌گذاری

توابع زیر برای نماد صندوق سرمایه‌گذاری هستند و با صورت‌های متداول ناشر صنعتی فرق دارند:

```python
fund_income = cp.fund_income_statement("یک صندوق", max_reports=1)
net_assets = cp.fund_net_assets("یک صندوق", max_reports=1)
net_assets_activity = cp.fund_net_assets_activity("یک صندوق", max_reports=1)
fund_cash_flow = cp.fund_cash_flow_statement("یک صندوق", max_reports=1)
```

کتابخانه منوی شیت هر اطلاعیهٔ صندوق را بررسی می‌کند. «فعالیت خالص دارایی‌ها» به‌عنوان صورت جریان وجوه نقد استفاده نمی‌شود؛ اگر شیت جریان نقد واقعاً در اطلاعیه نباشد، با شیت دیگری جایگزین نخواهد شد.

## بازهٔ زمانی

تاریخ‌ها شمسی و با قالب `YYYY/MM/DD` هستند. برای محدودکردن جست‌وجو، `from_date`، `to_date` یا هر دو را مشخص کنید:

```python
reports = cp.income_statement(
    "فولاد",
    from_date="1404/01/01",
    to_date="1404/12/29",
    max_reports=5,
)
```

- `from_date`: ابتدای بازهٔ انتشار اطلاعیه‌ها
- `to_date`: انتهای بازهٔ انتشار اطلاعیه‌ها
- `max_reports`: حداکثر تعداد گزارش‌های برگشتی

اگر تاریخ شروع مشخص نشود، سیاست پیش‌فرض جست‌وجوی کتابخانه اعمال می‌شود. برای گزارش‌های قدیمی‌تر، `from_date` را صریح تنظیم کنید.

## مدل خروجی و ذخیرهٔ داده

توابع صورت مالی، معمولاً فهرستی از `FinancialReport` برمی‌گردانند. فیلدهای پرکاربرد:

- `tracing_no`: شماره پیگیری اطلاعیه
- `title`: عنوان اطلاعیه
- `period_end_to_date` و نام مستعار `period_end`: پایان دوره
- `statement_kind`: نوع صورت، در صورت تشخیص یا تعیین از API درخواست‌شده
- `sheet_id`، `sheet_title` و `sheet_alias`: مشخصات شیت دریافت‌شده
- `row_code_df`: DataFrame اصلی با سرفصل‌های صورت
- `tables`: DataFrameهای جدول‌های datasource با نام‌های قابل‌خواندن
- `raw`: پاسخ ساختاریافتهٔ datasource

```python
report = cp.income_statement("فولاد", max_reports=1)[0]
report.to_csv("income.csv")
report.to_excel("income.xlsx")
report.to_json("income.json")
```

گزارش‌های جدولی مانند شرکت‌های فرعی و اعضای هیئت‌مدیره از `PortfolioReport` استفاده می‌کنند و DataFrame آن‌ها در `grid_df` قرار دارد.

## زمان‌بندی درخواست‌ها

کتابخانه به‌صورت پیش‌فرض شروع درخواست‌های شبکه را با حداقل فاصلهٔ ۱ ثانیه انجام می‌دهد (حداکثر حدود ۱ درخواست در ثانیه). این مقدار برای جلوگیری از burstهای ناخواسته، از جمله در فراخوانی‌های هم‌زمان، اعمال می‌شود؛ پاسخ‌های cache‌شده درخواست شبکه محسوب نمی‌شوند. retry خودکار به‌صورت پیش‌فرض خاموش است. اگر کدال پاسخ محدودیت نرخ (`429`) بدهد، `RateLimitError` به فراخواننده تحویل داده می‌شود تا برنامه دربارهٔ انتظار و ادامه تصمیم بگیرد.

برای تغییر نرخ، از `configure` یا متغیرهای محیطی استفاده کنید. برای نمونه، تأخیر پیش‌فرض را خاموش کنید:

```python
cp.configure(min_delay=0, max_delay=0)
```

یا در محیط، `CODAL_MIN_DELAY` و `CODAL_MAX_DELAY` را تنظیم کنید. `safe_mode()` همچنان پروفایل محافظه‌کارانه‌تری با فاصلهٔ بیشتر است؛ `fast_mode()` نیز پروفایل سریع‌ترِ اختیاری است.

timeout هر درخواست را هم از برنامهٔ خودتان تنظیم کنید:

```python
cp.configure(timeout=45.0)
```

یا پیش از اجرای ربات مقدار `CODAL_TIMEOUT` را در محیط تنظیم کنید. در صورت استفاده از `CodalHTTPClient`، مقدار `timeout` را در `CodalConfig` قرار دهید.

## Cache

Cache برای استفادهٔ مجدد از پاسخ‌های دریافت‌شده و کاهش درخواست‌های تکراری در نظر گرفته شده است:

```python
cp.clear_cache()
```

برای تنظیم مسیر cache یا برخی گزینه‌های HTTP از متغیرهای محیطی استفاده کنید:

```bash
export CODAL_CACHE_DIR=~/bourse_reports/codal_cache
export CODAL_TIMEOUT=45
export CODAL_MAX_RETRIES=3
export CODAL_LOG_LEVEL=INFO
```

در PowerShell ویندوز:

```powershell
$env:CODAL_CACHE_DIR="$HOME\bourse_reports\codal_cache"
$env:CODAL_TIMEOUT="45"
$env:CODAL_MAX_RETRIES="3"
$env:CODAL_LOG_LEVEL="INFO"
```

## مدیریت خطاها

خطاهای کتابخانه از جمله موارد زیر قابل مدیریت‌اند:

```python
import alilnvest_codal as cp

try:
    reports = cp.income_statement("نماد_نامعتبر", max_reports=1)
except cp.SymbolNotFoundError as exc:
    print("نماد پیدا نشد:", exc)
except cp.RateLimitError as exc:
    print("محدودیت نرخ درخواست:", exc)
except cp.NetworkError as exc:
    print("خطای شبکه:", exc)
except cp.DataSourceError as exc:
    print("گزارش یا datasource قابل استفاده نبود:", exc)
```

- `SymbolNotFoundError`: نماد پیدا نشد.
- `RateLimitError`: کدال نرخ درخواست را محدود کرده است.
- `NetworkError`: ارتباط شبکه یا پاسخ HTTP با مشکل روبه‌رو شده است.
- `DataSourceError`: گزارش یا شیت ساختاریافتهٔ مورد انتظار قابل استفاده نبود.
- `ExcelParseError`: فایل یا جدول Excel قابل پردازش نبود.

فهرست خالی با exception فرق دارد: فهرست خالی یعنی تابع در جست‌وجوی انجام‌شده گزارشی برنگردانده؛ exception به معنی رخ‌دادن خطایی است که به شکل استثنا گزارش شده است.

## API غیرهم‌زمان

قابلیت Async اختیاری است:

```bash
python -m pip install "Alilnvest-Codal[async]"
```

نمونه:

```python
import asyncio
from alilnvest_codal import async_income_statement

async def main():
    reports = await async_income_statement("فولاد", max_reports=3)
    for report in reports:
        print(report.title, report.period_end)

asyncio.run(main())
```

## اطلاعات پروژه

| مشخصات | مقدار |
|---|---|
| نسخه | `1.10.0` |
| نام پروژه | `Alilnvest-Codal` |
| نام پکیج | `Alilnvest-Codal` |
| نام ماژول پایتون | `alilnvest_codal` |
| حداقل نسخهٔ Python | `3.10` |
| منبع داده | سامانهٔ کدال ایران |
| مجوز | MIT |

## پیوندهای رسمی

- [مخزن GitHub](https://github.com/Alilnvest/Alinvest-Codal)
- [صفحهٔ PyPI](https://pypi.org/project/Alilnvest-Codal/)
- [ثبت مشکل یا پیشنهاد](https://github.com/Alilnvest/Alinvest-Codal/issues)
- [کانال بله](https://ble.ir/Alilnvest)
- [کانال تلگرام](https://t.me/Alilnvest)

## مشارکت

برای گزارش اشکال یا پیشنهاد قابلیت، در مخزن GitHub یک Issue ایجاد کنید و نماد، تابع مورد استفاده، نسخهٔ کتابخانه و پیام خطا را در صورت امکان درج کنید. برای تغییرات کد، یک Pull Request با توضیح روشن و تست‌های مرتبط ارسال کنید. از قرار دادن کلیدها، توکن‌ها یا اطلاعات ورود در Issue، کد نمونه یا مخزن عمومی خودداری کنید.

## مجوز

این پروژه تحت مجوز MIT منتشر شده است. برای جزئیات، فایل [LICENSE](https://github.com/Alilnvest/Alinvest-Codal/blob/main/LICENSE) را در مخزن ببینید.

## سلب مسئولیت

Alilnvest-Codal ابزاری برای دریافت و پردازش اطلاعات منتشرشده در کدال است و به‌تنهایی توصیهٔ سرمایه‌گذاری محسوب نمی‌شود. صحت و دسترس‌پذیری داده‌ها به اطلاعیه‌های منتشرشده و وضعیت سرویس کدال وابسته است؛ داده‌های دریافتی را پیش از استفادهٔ عملیاتی بررسی کنید.

---

<p align="center">
  <a href="https://daramet.com/Alilnvest">
    <img src="https://img.shields.io/badge/حمایت%20از%20توسعه-Alilnvest-159e89" alt="حمایت از توسعهٔ Alilnvest">
  </a>
  <br>
  <a href="https://daramet.com/Alilnvest">حمایت مالی از توسعهٔ پروژه</a>
  <br><br>
  <strong>Alilnvest-Codal</strong><br>
  کتابخانهٔ پایتون برای داده‌های مالی و اطلاعیه‌های کدال ایران
</p>
