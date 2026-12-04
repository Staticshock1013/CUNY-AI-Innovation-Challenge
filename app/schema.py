"""Small, idempotent schema upgrades for local demo SQLite databases."""

from __future__ import annotations

from sqlalchemy import inspect, text

from .extensions import db


def ensure_campus_column() -> None:
    """Add UserPreference.campus to an existing database without losing data."""
    inspector = inspect(db.engine)
    if "user_preferences" not in inspector.get_table_names():
        return
    columns = {column["name"] for column in inspector.get_columns("user_preferences")}
    if "campus" in columns:
        return
    with db.engine.begin() as connection:
        connection.execute(
            text("ALTER TABLE user_preferences ADD COLUMN campus VARCHAR(80) NOT NULL DEFAULT 'BMCC'")
        )
        connection.execute(
            text("UPDATE user_preferences SET campus = 'BMCC' WHERE campus IS NULL OR campus = ''")
        )
