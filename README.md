<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Locale">
  </picture>
  <h1>Papilio Locale</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Format local values, translate messages and work with language-specific dates and calendars.

Use text normalization directly. Choose language packs and calendar conversions according to the locales you serve.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install .
```

## Example

```python
from papilio_locale import text

assert text.ascii_digits("۱۲۳") == "123"
```

## Optional features

`all`, `ar`, `calendar-chinese`, `calendar-civil`, `calendar-hijri`, `calendar-japanese`, `calendars`, `dates`, `de`, `en`, `es`, `fa`, `fr`, `hi`, `ja`, `pt`, `ru`, `tr`, `zh`

Example installation

```sh
python -m pip install ".[ar]"
```

## Related packages

[`papilio-helpers`](https://github.com/PapilioAPI/papilio-helpers) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-locale/issues)
