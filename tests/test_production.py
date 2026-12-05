import pytest

from app import create_app
from app.config import TestConfig
from app.extensions import db
from app.seed import seed_demo


def test_health_check_reports_database_and_ocr_status(client):
    response = client.get("/healthz")

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["status"] == "ok"
    assert payload["database"] == "ok"
    assert "ocr" in payload


def test_production_refuses_to_start_without_a_secret_key():
    class ProductionWithoutSecret(TestConfig):
        APP_ENV = "production"
        SECRET_KEY = None

    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        create_app(ProductionWithoutSecret)


def test_production_refuses_the_development_secret_key():
    class ProductionWithDevSecret(TestConfig):
        APP_ENV = "production"

    with pytest.raises(RuntimeError, match="SECRET_KEY"):
        create_app(ProductionWithDevSecret)


def test_login_page_hides_demo_credentials_when_disabled():
    class HiddenCredentials(TestConfig):
        SHOW_DEMO_CREDENTIALS = False

    response = create_app(HiddenCredentials).test_client().get("/auth/login")

    assert response.status_code == 200
    assert b"Officer123!" not in response.data
    assert b"Member123!" not in response.data


def test_seeded_demo_accounts_use_configured_passwords():
    class CustomPasswords(TestConfig):
        DEMO_OFFICER_PASSWORD = "Harbor-Lantern-42"
        DEMO_MEMBER_PASSWORD = "Maple-Signal-17"

    app = create_app(CustomPasswords)
    with app.app_context():
        db.drop_all()
        db.create_all()
        seed_demo(force=True)
    client = app.test_client()

    assert client.post("/auth/login", data={"username": "officer", "password": "Officer123!"}).status_code == 200
    assert client.post("/auth/login", data={"username": "officer", "password": "Harbor-Lantern-42"}).status_code == 302


def test_login_is_throttled_after_repeated_failures(app, client):
    limit = app.config["LOGIN_ATTEMPT_LIMIT"]
    for _ in range(limit):
        client.post("/auth/login", data={"username": "member", "password": "wrong-password"})

    response = client.post("/auth/login", data={"username": "member", "password": "Member123!"})

    assert response.status_code == 429
    assert b"Too many sign-in attempts" in response.data


def test_registration_is_throttled_per_client(app, client):
    app.config["REGISTER_ATTEMPT_LIMIT"] = 2
    for index in range(2):
        client.post(
            "/auth/register",
            data={"username": f"judge{index}", "password": "Synthetic-Pass-2026", "confirm_password": "Synthetic-Pass-2026"},
        )
        client.post("/auth/logout")

    response = client.post(
        "/auth/register",
        data={"username": "judge9", "password": "Synthetic-Pass-2026", "confirm_password": "Synthetic-Pass-2026"},
    )

    assert response.status_code == 429


def test_responses_include_security_headers(client):
    response = client.get("/auth/login")

    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "SAMEORIGIN"
    assert response.headers["Referrer-Policy"] == "strict-origin-when-cross-origin"


def test_trusted_proxy_marks_requests_as_https():
    class BehindProxy(TestConfig):
        TRUST_PROXY = True

    app = create_app(BehindProxy)
    response = app.test_client().get(
        "/healthz", headers={"X-Forwarded-Proto": "https", "X-Forwarded-For": "203.0.113.9"}
    )

    assert response.get_json()["scheme"] == "https"
