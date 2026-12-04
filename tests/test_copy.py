from pathlib import Path

from sqlalchemy import select

from app.ai.recommend import recommend_for_user
from app.extensions import db
from app.models import Club, User
from app.seed_data.cuny_clubs import CUNY_CLUB_NAMES
from app.utils import pluralize


def test_pluralize_helper():
    assert pluralize(0, "club") == "clubs"
    assert pluralize(1, "club") == "club"
    assert pluralize(2, "match") == "matches"
    assert pluralize(2, "availability window") == "availability windows"
    assert pluralize(2, "person", "people") == "people"


def test_seed_club_names_are_normalized():
    all_names = [name for names in CUNY_CLUB_NAMES.values() for name in names]
    assert "Association for Computing Machinery (ACM)" in all_names
    assert "Association for Computer Machinery (ACM)" not in all_names
    assert "ACM Association for Computing Machinery" not in all_names
    assert "Computer Programming Club" in all_names
    assert "Guttman Media Club" in all_names


def test_recommendation_reasons_use_readable_terms(app):
    with app.app_context():
        user = db.session.get(User, 2)
        clubs = db.session.scalars(select(Club).where(Club.campus == "BMCC")).all()
        results = recommend_for_user(user, clubs, top_n=5)
        text = " ".join(reason for result in results for reason in result.reasons)
        lowered = text.lower()
        assert " in ai," not in lowered
        assert "busines " not in lowered
        assert "hours." in lowered


def test_text_files_are_valid_utf8():
    roots = [Path("app/templates"), Path("docs"), Path("README.md"), Path("AGENTS.md")]
    checked = 0
    for root in roots:
        paths = [root] if root.is_file() else list(root.rglob("*"))
        for path in paths:
            if not path.is_file() or path.suffix.lower() not in {".html", ".md", ".py", ".css", ".js"}:
                continue
            path.read_bytes().decode("utf-8")
            checked += 1
    assert checked > 0
