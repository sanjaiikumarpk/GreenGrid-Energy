def test_health_and_version(client):
    health = client.get("/health")
    version = client.get("/version")

    assert health.status_code == 200
    assert health.get_json()["status"] == "healthy"
    assert version.status_code == 200
    assert version.get_json()["name"] == "GreenGrid Energy Solar Operations Portal"


def test_controlled_failure_enable_disable_and_recovery(client):
    enabled = client.post("/api/failure", json={"enabled": True})

    assert enabled.status_code == 200
    assert enabled.get_json()["failure_mode"] is True
    assert client.get("/health").status_code == 503

    disabled = client.post("/api/failure", json={"enabled": False})

    assert disabled.status_code == 200
    assert disabled.get_json()["failure_mode"] is False
    assert client.get("/health").status_code == 200


def test_invalid_failure_payload_returns_400(client):
    response = client.post("/api/failure", json={"enabled": "yes"})

    assert response.status_code == 400
    assert response.get_json()["status"] == 400


def test_failure_control_disabled_by_default():
    from app import create_app

    application = create_app({"TESTING": True, "ENABLE_FAILURE_SIMULATION": False})
    response = application.test_client().post("/api/failure", json={"enabled": True})

    assert response.status_code == 403
