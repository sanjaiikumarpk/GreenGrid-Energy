def test_dashboard_renders(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Operations overview" in response.data
    assert b"facility-grid" in response.data


def test_security_headers_are_present(client):
    response = client.get("/")

    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["Referrer-Policy"] == "no-referrer"
    assert "default-src 'self'" in response.headers["Content-Security-Policy"]
    assert "camera=()" in response.headers["Permissions-Policy"]


def test_oversized_request_returns_json_413(client):
    response = client.post(
        "/api/failure",
        data=b'{"enabled":"' + (b"x" * 65537) + b'"}',
        content_type="application/json",
    )

    assert response.status_code == 413
    assert response.get_json()["status"] == 413


def test_unknown_route_returns_json_404(client):
    response = client.get("/unknown")

    assert response.status_code == 404
    assert response.get_json()["error"] == "Not found"
