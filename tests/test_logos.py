"""Local illustrative club logos and directory verification."""

from pathlib import Path

from app.models import Club, User
from app.services import recommend
from app.seed_data.cuny_clubs import (
    CUNY_CLUB_NAMES,
    EXCLUDED_SHEET_LABELS,
    ILLUSTRATIVE_LOGOS,
)


def test_logo_files_match_existing_verified_clubs(app):
    static_root = Path(app.root_path) / "static"
    seen = set()
    with app.app_context():
        for (campus, name), record in ILLUSTRATIVE_LOGOS.items():
            assert name in CUNY_CLUB_NAMES[campus]
            club = Club.query.filter_by(campus=campus, name=name).one()
            assert club.image == record["file"]
            path = static_root / record["file"]
            assert path.suffix == ".webp"
            assert path.is_file()
            digest = path.read_bytes()
            assert digest not in seen
            seen.add(digest)
            assert club.image_alt.startswith("Illustrative demo logo")
            assert "Not an official" in club.artwork_note
            assert record["directory_name"] in club.artwork_note
        archery = Club.query.filter_by(campus="BARUCH", name="Archery Club").one()
        assert archery.image.endswith(".svg")
        assert archery.logo_record is None
        assert "generated demo illustration" in archery.artwork_note


def test_unverified_sheet_labels_are_not_seeded_as_clubs():
    names = {name.casefold() for clubs in CUNY_CLUB_NAMES.values() for name in clubs}
    assert any("smith" in item["label"].casefold() for item in EXCLUDED_SHEET_LABELS)
    assert any("crypto" in item["label"].casefold() for item in EXCLUDED_SHEET_LABELS)
    assert not any("smith" in name or "crypto" in name for name in names)


def test_discovery_search_and_profile_show_labeled_logos(member_client, app):
    discover = member_client.get("/discover")
    assert discover.status_code == 200
    body = discover.get_data(as_text=True)
    assert "images/logos/bmcc-anime.webp" in body
    assert "Illustrative demo logo for Anime Club" in body
    assert ">Illustrative<" in body
    assert "club-thumb-fallback" in body

    search = member_client.get("/discover?q=Photography")
    assert "images/logos/bmcc-photo.webp" in search.get_data(as_text=True)

    with app.app_context():
        club_id = Club.query.filter_by(campus="BMCC", name="Anime Club").one().id
    profile = member_client.get(f"/clubs/{club_id}")
    profile_body = profile.get_data(as_text=True)
    assert "images/logos/bmcc-anime.webp" in profile_body
    assert "Not an official club, campus, or CUNY logo" in profile_body
    assert "retrieved 2026-12-05" in profile_body


def test_recommendations_include_verified_logo_clubs(app):
    with app.app_context():
        member = User.query.filter_by(username_key="member").one()
        results = recommend(member, top_n=12, campus="BMCC")
        assert results
        assert any(item.club.image.startswith("images/logos/") for item in results)
        assert any(item.reasons for item in results)
