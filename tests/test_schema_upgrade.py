import sqlite3
from datetime import datetime

from werkzeug.security import generate_password_hash

from app import create_app
from app.config import TestConfig
from app.extensions import db
from app.models import Club, User


def test_legacy_database_upgrades_without_losing_rows(tmp_path):
    database_path = tmp_path / "legacy.sqlite3"
    created_at = datetime(2026, 12, 1, 12, 0, 0).isoformat(sep=" ")
    password_hash = generate_password_hash("Member123!")
    with sqlite3.connect(database_path) as connection:
        connection.executescript(
            """
            CREATE TABLE users (
                id INTEGER PRIMARY KEY,
                username VARCHAR(32) NOT NULL,
                username_key VARCHAR(32) NOT NULL UNIQUE,
                display_name VARCHAR(80) NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                created_at DATETIME NOT NULL
            );
            CREATE TABLE user_preferences (
                id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL UNIQUE,
                interests VARCHAR(500) NOT NULL DEFAULT '',
                free_text TEXT NOT NULL DEFAULT '',
                commitment INTEGER NOT NULL DEFAULT 3,
                meeting_style VARCHAR(40) NOT NULL DEFAULT 'Either',
                timezone VARCHAR(64) NOT NULL DEFAULT 'America/New_York',
                campus VARCHAR(80) NOT NULL DEFAULT 'BMCC'
            );
            CREATE TABLE clubs (
                id INTEGER PRIMARY KEY,
                name VARCHAR(120) NOT NULL,
                category VARCHAR(60) NOT NULL,
                campus VARCHAR(80) NOT NULL DEFAULT 'BMCC',
                description TEXT NOT NULL,
                meeting_day INTEGER NOT NULL DEFAULT 2,
                meeting_start TIME NOT NULL,
                meeting_end TIME NOT NULL,
                location VARCHAR(160) NOT NULL DEFAULT '',
                contact_email VARCHAR(160) NOT NULL DEFAULT '',
                emoji VARCHAR(16) NOT NULL DEFAULT '💡',
                accent VARCHAR(16) NOT NULL DEFAULT '#0b63f6',
                image VARCHAR(160) NOT NULL DEFAULT '',
                created_by_id INTEGER,
                created_at DATETIME NOT NULL
            );
            """
        )
        connection.execute(
            "INSERT INTO users (id, username, username_key, display_name, password_hash, created_at) "
            "VALUES (1, 'member', 'member', 'Maya Chen', ?, ?)",
            (password_hash, created_at),
        )
        connection.execute(
            "INSERT INTO user_preferences (user_id, campus) VALUES (1, 'BMCC')"
        )
        connection.execute(
            "INSERT INTO clubs (id, name, category, campus, description, meeting_day, meeting_start, "
            "meeting_end, emoji, created_by_id, created_at) "
            "VALUES (1, 'Anime Club', 'Gaming', 'BMCC', 'Weekly meetup', 2, '18:00:00', '20:00:00', "
            "'💡', 1, ?)",
            (created_at,),
        )

    class LegacyConfig(TestConfig):
        SQLALCHEMY_DATABASE_URI = f"sqlite:///{database_path}"
        AUTO_SEED = True

    app = create_app(LegacyConfig)
    with app.app_context():
        member = db.session.get(User, 1)
        club = db.session.get(Club, 1)
        assert member.username == "member"
        assert member.check_password("Member123!")
        assert member.preferences.campus == "BMCC"
        assert member.preferences.campus_locked is False
        assert member.is_admin is False
        assert club.name == "Anime Club"
        assert club.approval_status == "APPROVED"
        assert club.advisor_name == ""
        assert db.session.get(User, 1).id == 1
        tables = set(db.inspect(db.engine).get_table_names())
        assert "security_answers" in tables
