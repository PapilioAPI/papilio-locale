<div align="center" dir="rtl">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Locale">
  </picture>
  <h1>Papilio Locale</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-locale/blob/main/CHANGELOG.md"><img alt="Repository version 0.0.1" src="https://img.shields.io/badge/version-0.0.1-2458B8"></a>
    <a href="https://pypi.org/project/papilio-locale/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-locale?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-locale/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-locale/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-locale/tree/main/docs">مستندات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/releases">انتشارها</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/blob/main/CHANGELOG.md">تغییرات</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/blob/main/CONTRIBUTING.md">مشارکت</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/issues">گزارش مشکل</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/blob/main/README.md">English</a>
  </p>
</div>

<div dir="rtl">

قالب‌بندی داده‌های محلی، ترجمهٔ پیام و کار با تاریخ و تقویم‌های مختلف.

برای یکدست‌سازی متن از ابزارهای پایه استفاده کنید. بستهٔ زبانی و تبدیل تقویم را متناسب با کاربران نصب کنید.

## نصب

<div dir="ltr">

```sh
python -m pip install "papilio-locale[de]"
```

</div>

## نمونهٔ استفاده

مبلغ را نمایش دهید، عدد اعشاری بخوانید و زمان UTC را به وقت برلین تبدیل کنید. تاریخ محلی در این مثال یک روز جلو می‌رود.

<div dir="ltr">

```python
from datetime import UTC, datetime
from decimal import Decimal

from papilio_locale.formatting import Locale

report = Locale("de-DE", timezone="Europe/Berlin")
assert report.currency(Decimal("1234.50"), "EUR") == "1.234,50\xa0€"
assert report.parse_decimal("1.234,50") == Decimal("1234.50")
assert (
    report.datetime(
        datetime(2024, 3, 19, 23, 30, tzinfo=UTC),
        style="yyyy-MM-dd HH:mm",
    )
    == "2024-03-20 00:30"
)
```

</div>

## امکانات اختیاری

`all`, `ar`, `calendar-chinese`, `calendar-civil`, `calendar-hijri`, `calendar-japanese`, `calendars`, `dates`, `de`, `en`, `es`, `fa`, `fr`, `hi`, `ja`, `pt`, `ru`, `tr`, `zh`

<div dir="ltr">

```sh
python -m pip install "papilio-locale[ar]"
```

</div>

## بسته‌های مرتبط

[`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

## مجوز

کد این پروژه با [مجوز MIT](https://github.com/PapilioAPI/papilio-locale/blob/main/LICENSE) منتشر می‌شود.

---

[معماری](https://github.com/PapilioAPI/papilio-locale/blob/main/ARCHITECTURE.md) · [مشارکت](https://github.com/PapilioAPI/papilio-locale/blob/main/CONTRIBUTING.md) · [امنیت](https://github.com/PapilioAPI/papilio-locale/blob/main/SECURITY.md)

</div>
