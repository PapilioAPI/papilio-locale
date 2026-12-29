<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Locale">
  </picture>
  <h1>Papilio Locale</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

قالب‌بندی داده‌های محلی، ترجمهٔ پیام و کار با تاریخ و تقویم‌های مختلف.

برای یکدست‌سازی متن از ابزارهای پایه استفاده کنید. بستهٔ زبانی و تبدیل تقویم را متناسب با کاربران نصب کنید.

## نصب از کد محلی

پایتون >=3.11 · دستور را از ریشهٔ مخزن در یک محیط مجازی اجرا کنید.

```sh
python -m pip install .
```

## نمونه

```python
from papilio_locale import text

assert text.ascii_digits("۱۲۳") == "123"
```

## امکانات اختیاری

`all`, `ar`, `calendar-chinese`, `calendar-civil`, `calendar-hijri`, `calendar-japanese`, `calendars`, `dates`, `de`, `en`, `es`, `fa`, `fr`, `hi`, `ja`, `pt`, `ru`, `tr`, `zh`

نمونهٔ نصب

```sh
python -m pip install ".[ar]"
```

## بسته‌های مرتبط

[`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [همهٔ بسته‌های Papilio](https://github.com/PapilioAPI/papilio/blob/main/README.fa.md#ابزارهای-اکوسیستم)

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-locale/issues)
