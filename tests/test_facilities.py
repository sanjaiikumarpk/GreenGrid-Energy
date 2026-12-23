def test_facility_list_and_summary(client):
    response = client.get("/api/facilities")

    assert response.status_code == 200
    data = response.get_json()
    assert len(data["facilities"]) == 3

    summary = client.get("/api/summary").get_json()
    assert summary == {
        "total_facilities": 3,
        "total_installed_capacity_kw": 1250,
        "total_generation_kw": 690,
        "operational_count": 1,
        "warning_count": 1,
        "offline_count": 1,
    }


def test_facility_detail_and_utilization(client):
    response = client.get("/api/facilities/coimbatore-solar-park")

    assert response.status_code == 200
    facility = response.get_json()
    assert facility["name"] == "Coimbatore Solar Park"
    assert facility["current_output_kw"] == 480
    assert facility["utilization_percent"] == 96.0


def test_unknown_facility_returns_json_404(client):
    response = client.get("/api/facilities/not-real")

    assert response.status_code == 404
    assert response.get_json()["error"] == "Facility not found"
