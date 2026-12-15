from unicodedata import decimal


def ascii_digits(value: str, /) -> str:
    """Convert Unicode decimal digits to ASCII and preserve surrounding text."""
    if value.isascii():
        return value
    digits = (decimal(char, char) for char in value)
    return "".join(str(digit) for digit in digits)
