from urllib.parse import parse_qs, urlparse

from sqlalchemy import select

from app.extensions import db
from app.models import Notification, NotificationPreference


def test_ics_download(member_client):
    response = member_client.get("/events/1/calendar.ics")
    assert response.status_code == 200
    assert "text/calendar" in response.content_type
    body = response.data.decode("utf-8")
    assert "BEGIN:VCALENDAR" in body
    assert "BEGIN:VEVENT" in body
    assert "SUMMARY:BMCC AI Innovation Kickoff" in body
    assert "DTSTART" in body
    assert "DTEND" in body
    assert "END:VCALENDAR" in body


def test_google_calendar_url(member_client):
    response = member_client.get("/events/1/google-calendar")
    assert response.status_code == 302
    location = response.headers["Location"]
    parsed = urlparse(location)
    assert parsed.netloc == "calendar.google.com"
    query = parse_qs(parsed.query)
    assert query["action"] == ["TEMPLATE"]
    assert "BMCC AI Innovation Kickoff" in query["text"][0]
    assert "/" in query["dates"][0]


def test_notification_settings_validation(member_client):
    response = member_client.post(
        "/notifications/settings",
        data={
            "sms_opt_in": "y",
            "phone": "not-a-phone",
            "calendar_email_opt_in": "y",
            "email": "not-an-email",
            "event_alerts": "y",
            "announcement_alerts": "y",
        },
    )
    assert response.status_code == 200
    assert b"valid mobile phone" in response.data or b"valid email" in response.data


def test_notification_settings_save(member_client, app):
    response = member_client.post(
        "/notifications/settings",
        data={
            "sms_opt_in": "y",
            "phone": "(212) 555-0199",
            "calendar_email_opt_in": "y",
            "email": "maya@example.com",
            "event_alerts": "y",
            "announcement_alerts": "y",
        },
        follow_redirects=True,
    )
    assert response.status_code == 200
    with app.app_context():
        preference = db.session.scalar(
            select(NotificationPreference).where(NotificationPreference.user_id == 2)
        )
        assert preference.sms_opt_in is True
        assert preference.phone == "+12125550199"
        assert preference.calendar_email_opt_in is True
        assert preference.email == "maya@example.com"


def test_mark_all_read(member_client, app):
    member_client.post("/notifications/read-all")
    with app.app_context():
        unread = db.session.scalar(
            select(Notification).where(Notification.user_id == 2, Notification.read_at.is_(None))
        )
        assert unread is None
