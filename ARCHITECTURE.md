# Papilio Locale architecture

Format local values, translate messages and work with language-specific dates and calendars.

## Usage boundary

Use text normalization directly. Choose language packs and calendar conversions according to the locales you serve.

## Package boundary

The repository builds `papilio_locale` from the directory of the same name at the repository root. Start at [the public API](papilio_locale/__init__.py).

The package groups its public code under `ar`, `calendars`, `dates`, `de`, `en`, `es`, `fa`, `formatting.py`, `fr`, `hi`, `ja`, `messages.py`, `pt`, `ru`, `text.py`, `tr`, `zh`.

This package has no runtime dependency on another Papilio project.
