import io
import shutil
from datetime import date, datetime, time
from pathlib import Path
from types import SimpleNamespace

import pytest
from sqlalchemy import select

from app.ai.analytics import club_health
from app.ai.ocr import ExtractionError, extract_flyer, validate_upload
from app.ai.recommend import recommend_for_user
from app.ai.schedule import CONFLICT, FIT, NOT_SET, PARTIAL, evaluate_interval, evaluate_weekly
from app.extensions import db
from app.models import Club, Event, FlyerExtraction, User


def window(day, start, end):
    return SimpleNamespace(day_of_week=day, start_time=start, end_time=end)


def test_schedule_fit_partial_and_conflict():
    monday = date(2026, 12, 7)
    windows = [window(0, time(17, 0), time(22, 0))]
    fit = evaluate_interval(datetime.combine(monday, time(18, 0)), datetime.combine(monday, time(20, 0)), windows)
    assert fit.status == FIT
    assert fit.overlap_minutes == 120
    partial = evaluate_interval(
        datetime.combine(monday, time(21, 0)),
        datetime.combine(monday, time(23, 0)),
        windows,
    )
    assert partial.status == PARTIAL
    assert partial.overlap_minutes == 60
    conflict = evaluate_interval(
        datetime.combine(monday, time(9, 0)), datetime.combine(monday, time(10, 0)), windows
    )
    assert conflict.status == CONFLICT
    no_windows = evaluate_interval(
        datetime.combine(monday, time(9, 0)), datetime.combine(monday, time(10, 0)), []
    )
    assert no_windows.status == NOT_SET


def test_weekly_schedule_fit():
    windows = [window(2, time(17, 0), time(22, 0))]
    result = evaluate_weekly(2, time(18, 0), time(20, 0), windows)
    assert result.status == FIT


def test_recommendations_have_explanations_and_scores(app):
    with app.app_context():
        user = db.session.get(User, 2)
        clubs = db.session.scalars(select(Club).where(Club.campus == "BMCC")).all()
        results = recommend_for_user(user, clubs, top_n=5)
        assert len(results) == 5
        assert results[0].percent >= results[-1].percent
        assert all(item.reasons for item in results)
        assert all(item.factors for item in results)
        assert any(item.club.campus == "BMCC" for item in results[:3])


def test_analytics_health(app):
    with app.app_context():
        club = db.session.get(Club, 1)
        health = club_health(club)
        assert 0 <= health["score"] <= 100
        assert health["label"] in {"Thriving", "Active", "Needs momentum"}
        assert health["insights"]


def test_validate_upload_rejects_text():
    with pytest.raises(ExtractionError):
        validate_upload("flyer.png", b"not an image")


def _tesseract_available():
    if shutil.which("tesseract"):
        return True
    return Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe").exists()


@pytest.mark.skipif(not _tesseract_available(), reason="Tesseract is not installed")
def test_ocr_extracts_event_fields():
    sample = Path("tests/fixtures/sample_flyer.png")
    assert sample.exists(), "Run tests/fixtures generation or include the sample flyer."
    result = extract_flyer(
        sample.read_bytes(),
        sample.name,
        tesseract_cmd=r"C:\Program Files\Tesseract-OCR\tesseract.exe" if Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe").exists() else None,
    )
    fields = result["fields"]
    assert "KICKOFF" in fields["title"].upper()
    assert fields["event_date"] == "2026-12-12"
    assert fields["start_time"] == "18:00"
    assert fields["end_time"] == "20:00"
    assert "N-402" in fields["location"]
    assert fields["category"] == "Technology"
    assert result["confidence"]["ocr"] > 0


def test_flyer_upload_and_review_flow(officer_client, app, monkeypatch):
    sample = Path("tests/fixtures/sample_flyer.png")
    assert sample.exists()
    from app import officer_routes

    monkeypatch.setattr(
        officer_routes,
        "extract_flyer",
        lambda data, filename, tesseract_cmd=None: {
            "fields": {
                "title": "Extracted Hackathon",
                "event_date": "2026-12-20",
                "start_time": "10:00",
                "end_time": "16:00",
                "location": "N-402",
                "category": "Technology",
                "campus": "BMCC",
                "description": "A hackathon extracted from a flyer.",
            },
            "confidence": {"ocr": 0.9, "title": 0.9, "date": 0.9, "location": 0.9},
            "warnings": [],
            "raw_text": "Extracted Hackathon\nDecember 20, 2026\n10:00 AM - 4:00 PM\nN-402",
        },
    )
    response = officer_client.post(
        "/officer/flyers",
        data={"club_id": "1", "file": (io.BytesIO(sample.read_bytes()), "sample_flyer.png")},
        content_type="multipart/form-data",
    )
    assert response.status_code == 302
    assert "/officer/flyers/" in response.headers["Location"]
    with app.app_context():
        extraction = db.session.scalar(select(FlyerExtraction))
        assert extraction is not None
        extraction_id = extraction.id
    review = officer_client.get(f"/officer/flyers/{extraction_id}")
    assert review.status_code == 200
    assert b"Extracted Hackathon" in review.data
    publish = officer_client.post(
        f"/officer/flyers/{extraction_id}",
        data={
            "club_id": "1",
            "title": "Extracted Hackathon",
            "description": "Published from a flyer",
            "event_date": "2026-12-20",
            "start_time": "10:00",
            "end_time": "16:00",
            "location": "N-402",
            "category": "Technology",
        },
        follow_redirects=True,
    )
    assert publish.status_code == 200
    with app.app_context():
        event = db.session.scalar(select(Event).where(Event.title == "Extracted Hackathon"))
        assert event is not None
        assert db.session.get(FlyerExtraction, extraction_id).status == "PUBLISHED"
