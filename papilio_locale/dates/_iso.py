from datetime import date, datetime, time

from ..text import ascii_digits


def parse_date(value: str, /) -> date:
    """Parse an ISO date."""
    stripped = value.strip()
    normalized = ascii_digits(stripped)
    return date.fromisoformat(normalized)


def parse_time(value: str, /) -> time:
    """Parse an ISO time, with an optional UTC offset."""
    stripped = value.strip()
    normalized = ascii_digits(stripped)
    return time.fromisoformat(normalized)


def parse_datetime(value: str, /) -> datetime:
    """Parse an ISO timestamp with an explicit UTC offset."""
    stripped = value.strip()
    normalized = ascii_digits(stripped)
    result = datetime.fromisoformat(normalized)
    if result.utcoffset() is None:
        raise ValueError("An ISO timestamp must include a UTC offset.")
    return result
