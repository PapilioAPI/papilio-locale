from typing import cast

from inflect import engine

_words = engine()


def plural(noun: str, /, *, count: int = 2) -> str:
    """Choose the English noun form for a count."""
    return _words.plural_noun(noun, count)


def ordinal(value: int, /) -> str:
    value_text = str(value)
    return _words.ordinal(value_text)


def number_to_words(value: int, /) -> str:
    value_text = str(value)
    words = _words.number_to_words(value_text, wantlist=False)
    return cast(str, words)
