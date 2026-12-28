# Papilio Locale examples

> Development checkout · [Install from source](../README.md#install-from-source) first. Use the matching checkout for any Papilio package named in the examples.

## Quickstart

Install Papilio Locale on Python 3.11–3.14.

```sh
python -m pip install papilio-locale
```

Save this as `example.py` and run `python example.py`. It prints `1.234,50 €`.

```python
from decimal import Decimal

from papilio_locale.formatting import Locale

report = Locale("de-DE", timezone="Europe/Berlin")
print(report.currency(Decimal("1234.50"), "EUR"))
```

| Capability | What you can do |
| --- | --- |
| Formatting | Format numbers, currencies, units, lists, relative time, and date ranges. Parse localized decimal input. |
| Languages and translation | Use gettext catalogs and opt-in operations for twelve languages, including Persian normalization and Jalali dates. |
| Dates and timezones | Parse ISO or human dates, validate ambiguous or nonexistent wall times, and add Gregorian months. |
| Calendars | Convert Jalali, Umm al-Qura, Japanese-era, Chinese lunar, and additional civil dates. |

See the [language and formatting guide](https://github.com/amupouya/papilio-locale/blob/main/docs/locale.md), the
[dates and calendars guide](https://github.com/amupouya/papilio-locale/blob/main/docs/dates.md), and the [contributor guide](https://github.com/amupouya/papilio-locale/blob/main/CONTRIBUTING.md).

Powered by [Babel](https://babel.pocoo.org/), Python's gettext and zoneinfo,
and optional native language and calendar libraries.
