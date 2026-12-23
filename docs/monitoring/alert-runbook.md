# GreenGrid Alert Runbook

## Green Grid Application Unavailable

Symptoms:

- `greengrid_application_available` equals 0.
- `/health` returns HTTP 503.

Checks:

```bash
docker compose ps
curl -i http://127.0.0.1:5000/health
docker compose logs --tail=100 greengrid-app
```

Recovery:

- Confirm controlled failure mode is disabled.
- Restart the container if the process or network is unhealthy.
- Obtain human approval before changing production behavior.

## Greengrid Prometheus Target Unavailable

Checks:

- Open `http://localhost:9090/targets`.
- Confirm Docker publishes port 5000.
- Confirm the container is healthy.

```bash
sudo ss -ltnp | grep 5000
docker compose ps
curl -fsS http://127.0.0.1:5000/metrics
```

## Greengrid High HTTP Error Rate

Check the application and Grafana request-rate panels. Search container logs for 500 responses and review the endpoint label.

## Greengrid High Request Latency

Check the p95 and p50 panels. Check container CPU, memory and process health. Preserve the request labels and avoid changing endpoint cardinality.

## Greengrid Container Unavailable

This alert is pending because no container metrics exporter is currently installed. If cAdvisor is added, expose port 8080 on the host and verify `up{job="greengrid_container"}`.
