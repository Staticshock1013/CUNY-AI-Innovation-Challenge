from __future__ import annotations

from datetime import UTC, datetime
from urllib.parse import urlencode
from zoneinfo import ZoneInfo

from flask import url_for
from icalendar import Calendar as ICalendar
from icalendar import Event as ICalEvent


EASTERN = ZoneInfo("America/New_York")


def _utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        value = value.replace(tzinfo=EASTERN)
    return value.astimezone(ZoneInfo("UTC"))


def google_calendar_url(event, external: bool = False) -> str:
    start = _utc(event.start_at).strftime("%Y%m%dT%H%M%SZ")
    end = _utc(event.end_at).strftime("%Y%m%dT%H%M%SZ")
    params = {
        "action": "TEMPLATE",
        "text": event.title,
        "dates": f"{start}/{end}",
        "details": event.description or f"{event.club.name} event",
        "location": event.location or event.club.location,
        "ctz": "America/New_York",
    }
    return "https://calendar.google.com/calendar/render?" + urlencode(params)


def ics_bytes(event) -> bytes:
    calendar = ICalendar()
    calendar.add("prodid", "-//CUNY ClubHub//EN")
    calendar.add("version", "2.0")
    calendar.add("calscale", "GREGORIAN")
    calendar.add("method", "PUBLISH")
    item = ICalEvent()
    item.add("uid", f"clubhub-event-{event.id}@cuny-clubhub.local")
    item.add("dtstamp", datetime.now(UTC))
    item.add("summary", event.title)
    item.add("description", event.description or f"{event.club.name} event")
    item.add("location", event.location or event.club.location)
    item.add("dtstart", event.start_at.replace(tzinfo=EASTERN))
    item.add("dtend", event.end_at.replace(tzinfo=EASTERN))
    item.add("url", google_calendar_url(event))
    calendar.add_component(item)
    return calendar.to_ical()


def calendar_links(event) -> tuple[str, str]:
    return google_calendar_url(event), url_for("events.download_ics", event_id=event.id)
