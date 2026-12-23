def test_metrics_endpoint_is_prometheus_compatible(client):
    response = client.get("/metrics")

    assert response.status_code == 200
    assert "text/plain" in response.content_type
    body = response.get_data(as_text=True)
    assert "greengrid_facility_summary" in body
    assert 'metric="total_generation_kw"' in body
