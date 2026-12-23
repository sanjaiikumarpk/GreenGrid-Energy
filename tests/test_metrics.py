def test_metrics_endpoint_is_prometheus_compatible(client):
    client.get("/health")
    response = client.get("/metrics")

    assert response.status_code == 200
    assert "text/plain" in response.content_type
    body = response.get_data(as_text=True)
    assert "greengrid_http_requests_total" in body
    assert "greengrid_http_request_duration_seconds" in body
    assert "greengrid_application_available" in body
    assert "greengrid_total_generation_kw" in body
    assert "greengrid_facility_generation_kw" in body
