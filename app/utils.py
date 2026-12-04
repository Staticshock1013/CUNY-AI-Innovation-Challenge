from __future__ import annotations

from datetime import date, datetime, time
from typing import Optional

import phonenumbers
from flask import request

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAY_SHORT = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def format_time(value: Optional[time]) -> str:
    if value is None:
        return ""
    hour = value.hour % 12 or 12
    suffix = "AM" if value.hour < 12 else "PM"
    return f"{hour}:{value.minute:02d} {suffix}"


def format_date(value: datetime | date) -> str:
    if isinstance(value, datetime):
        value = value.date()
    return f"{value.strftime('%a, %b')} {value.day}, {value.year}"


def format_datetime(value: datetime) -> str:
    return f"{format_date(value)} · {format_time(value.time())}"


def relative_time(value: datetime) -> str:
    now = datetime.now()
    delta = now - value
    seconds = int(delta.total_seconds())
    if seconds < 60:
        return "Just now"
    if seconds < 3600:
        minutes = seconds // 60
        return f"{minutes} min ago"
    if seconds < 86400:
        hours = seconds // 3600
        return f"{hours} hr ago"
    if seconds < 604800:
        days = seconds // 86400
        return f"{days} day{'s' if days != 1 else ''} ago"
    return format_date(value)


def day_label(day: int, short: bool = False) -> str:
    return (DAY_SHORT if short else DAY_NAMES)[day % 7]


def normalize_phone(raw: str) -> Optional[str]:
    raw = (raw or "").strip()
    if not raw:
        return None
    try:
        parsed = phonenumbers.parse(raw, "US")
    except phonenumbers.NumberParseException:
        return None
    if not phonenumbers.is_valid_number(parsed):
        return None
    return phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164)


def is_htmx() -> bool:
    return request.headers.get("HX-Request") == "true"


def safe_next_url(value: str | None) -> str:
    if not value or not value.startswith("/") or value.startswith("//"):
        return "/"
    return value


def pluralize(count: int, singular: str, plural: str | None = None) -> str:
    """Return the singular or plural noun for a count."""
    if count == 1:
        return singular
    if plural is not None:
        return plural
    if singular.endswith(("s", "x", "z", "ch", "sh")):
        return f"{singular}es"
    if singular.endswith("y") and len(singular) > 1 and singular[-2].lower() not in "aeiou":
        return f"{singular[:-1]}ies"
    return f"{singular}s"
