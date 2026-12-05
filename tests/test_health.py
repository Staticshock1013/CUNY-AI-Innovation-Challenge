def test_healthz_reports_database(client):
    response = client.get("/healthz")
    assert response.status_code == 200
    payload = response.get_json()
    assert payload["status"] == "ok"
    assert payload["database"] == "ok"
    assert "ocr" in payload


def test_login_page_hides_demo_credentials(client):
    html = client.get("/auth/login").get_data(as_text=True)
    for secret in ("Member123!", "Officer123!", "Admin123!", "Pilot-Harbor-48!"):
        assert secret not in html
