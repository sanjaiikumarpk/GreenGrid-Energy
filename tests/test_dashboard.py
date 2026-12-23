def test_dashboard_renders(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"Operations overview" in response.data
    assert b"facility-grid" in response.data


def test_unknown_route_returns_json_404(client):
    response = client.get("/unknown")

    assert response.status_code == 404
    assert response.get_json()["error"] == "Not found"
