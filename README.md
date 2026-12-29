<div align="center">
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
    <a href="https://github.com/PapilioAPI/papilio-locale/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-locale/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Format local values, translate messages and work with language-specific dates and calendars.

Use text normalization directly. Choose language packs and calendar conversions according to the locales you serve.

## Installation

```sh
python -m pip install "papilio-locale[de]"
```

## Quickstart

Format a currency, parse a decimal and convert a UTC timestamp to Berlin time. The local date crosses midnight.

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

## Optional features

`all`, `ar`, `calendar-chinese`, `calendar-civil`, `calendar-hijri`, `calendar-japanese`, `calendars`, `dates`, `de`, `en`, `es`, `fa`, `fr`, `hi`, `ja`, `pt`, `ru`, `tr`, `zh`

```sh
python -m pip install "papilio-locale[ar]"
```

## Related packages

[`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-locale/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-locale/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-locale/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-locale/blob/main/SECURITY.md)
