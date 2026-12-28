<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Locale">
  </picture>
  <h1>Papilio Locale</h1>
</div>

[English](README.md) · [راهنما](docs/README.md) · [معماری](ARCHITECTURE.md) · [مشارکت](CONTRIBUTING.md) · [امنیت](SECURITY.md) · [MIT](LICENSE)

قالب‌بندی داده‌های محلی، ترجمهٔ پیام و کار با تاریخ و تقویم‌های مختلف.

برای یکدست‌سازی متن از ابزارهای پایه استفاده کنید. بستهٔ زبانی و تبدیل تقویم را متناسب با کاربران نصب کنید.

## نصب از سورس

نسخهٔ توسعه • پایتون >=3.11. در محیط مجازی و از ریشهٔ مخزن اجرا کنید.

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

[راهنمای استفاده و تنظیمات](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-locale/issues)
