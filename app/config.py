import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
INSTANCE_DIR = BASE_DIR / "instance"
DEVELOPMENT_SECRET_KEY = "cuny-clubhub-local-development-key"


def _env_flag(name: str, default: bool) -> bool:
    value = os.environ.get(name)
    if value is None or value.strip() == "":
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


APP_ENV = os.environ.get("APP_ENV", "development").strip().lower()
IS_PRODUCTION = APP_ENV == "production"


class Config:
    APP_ENV = APP_ENV
    SECRET_KEY = os.environ.get("SECRET_KEY") or (None if IS_PRODUCTION else DEVELOPMENT_SECRET_KEY)
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or (
        f"sqlite:///{(INSTANCE_DIR / 'clubhub.sqlite3').as_posix()}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024
    UPLOAD_FOLDER = os.environ.get("UPLOAD_FOLDER") or str(INSTANCE_DIR / "uploads")
    WTF_CSRF_TIME_LIMIT = None
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = _env_flag("SESSION_COOKIE_SECURE", IS_PRODUCTION)
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SAMESITE = "Lax"
    REMEMBER_COOKIE_SECURE = SESSION_COOKIE_SECURE
    PREFERRED_URL_SCHEME = "https" if IS_PRODUCTION else "http"
    TRUST_PROXY = _env_flag("TRUST_PROXY", False)
    TESSERACT_CMD = os.environ.get("TESSERACT_CMD", "")
    SMS_PROVIDER = os.environ.get("SMS_PROVIDER", "simulated")
    TWILIO_ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID", "")
    TWILIO_AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN", "")
    TWILIO_FROM_NUMBER = os.environ.get("TWILIO_FROM_NUMBER", "")
    TIMEZONE = "America/New_York"
    AUTO_SEED = _env_flag("AUTO_SEED", True)
    DEMO_OFFICER_PASSWORD = os.environ.get("DEMO_OFFICER_PASSWORD") or "Officer123!"
    DEMO_MEMBER_PASSWORD = os.environ.get("DEMO_MEMBER_PASSWORD") or "Member123!"
    SHOW_DEMO_CREDENTIALS = _env_flag("SHOW_DEMO_CREDENTIALS", not IS_PRODUCTION)
    LOGIN_ATTEMPT_LIMIT = int(os.environ.get("LOGIN_ATTEMPT_LIMIT", "10"))
    LOGIN_ATTEMPT_WINDOW_SECONDS = 300
    REGISTER_ATTEMPT_LIMIT = int(os.environ.get("REGISTER_ATTEMPT_LIMIT", "40"))
    REGISTER_ATTEMPT_WINDOW_SECONDS = 3600


class TestConfig(Config):
    TESTING = True
    APP_ENV = "test"
    SECRET_KEY = DEVELOPMENT_SECRET_KEY
    AUTO_SEED = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    WTF_CSRF_ENABLED = False
    UPLOAD_FOLDER = str(INSTANCE_DIR / "uploads-test")
    SMS_PROVIDER = "simulated"
    SESSION_COOKIE_SECURE = False
    REMEMBER_COOKIE_SECURE = False
    TRUST_PROXY = False
    DEMO_OFFICER_PASSWORD = "Officer123!"
    DEMO_MEMBER_PASSWORD = "Member123!"
    SHOW_DEMO_CREDENTIALS = True
