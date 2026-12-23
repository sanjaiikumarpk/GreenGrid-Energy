# INC-001 – GreenGrid Solar Operations Portal Unavailable

## Status

Simulated incident exercise. It must not be performed against Azure production infrastructure.

## Detection

1. Start the local Docker container.
2. Enable failure simulation only in the local container configuration or test process.
3. Wait for the application availability metric and health endpoint to become unhealthy.
4. Confirm Prometheus cannot observe a healthy application when the target is intentionally stopped or failure mode is active.
5. Observe `GreenGridApplicationUnavailable` and `GreenGridPrometheusTargetUnavailable` in Alertmanager or the Prometheus alerts view.

## Investigation

1. Open the Application Overview Grafana dashboard.
2. Compare health, request rate, 5xx rate and p95 latency before and after the failure.
3. Inspect Prometheus target status at `http://localhost:9090/targets`.
4. Inspect container logs:

```bash
cd /root/GreenGrid-Energy
docker compose logs --tail=100 greengrid-app
docker compose ps
```

5. Check Flask health directly:

```bash
curl -i http://127.0.0.1:5000/health
```

## Impact

Record the affected local environment, time period, request impact and synthetic facility data affected. No real operational decision should be made from this exercise.

## Hypotheses

- Container stopped or restarted.
- Host port unavailable.
- Controlled failure mode enabled.
- Invalid container environment configuration.
- Prometheus scrape target misconfigured.

## Recovery approval

Before recovery, the human operator must record approval in this document:

- Approved by: `Human operator approval received in Phase 6 session`
- Approval time: `2026-12-23`
- Recovery action: disable the controlled failure flag and verify health and Prometheus availability

## Recovery

```bash
cd /root/GreenGrid-Energy
docker compose up -d
docker compose ps
curl -fsS http://127.0.0.1:5000/health
```

## Verification

- Health endpoint returns HTTP 200.
- Prometheus target state is `UP`.
- `greengrid_application_available` equals 1.
- No active simulated availability or target alert remains.
- Synthetic summary API remains unchanged.

## Observed Evidence

- The container was rebuilt with the corrected metrics endpoint and one Gunicorn worker.
- The simulated failure control returned `{"failure_mode":true}`.
- `/health` returned HTTP 503 with `{"failure_mode":true,"status":"unhealthy"}`.
- Prometheus returned `greengrid_application_available=0` for the `greengrid_app` instance.
- Recovery set failure mode false; `/health` returned HTTP 200 and failure mode false.
- Prometheus returned `greengrid_application_available=1` after the recovery scrape.

## Root Cause

The simulated state was intentionally activated to exercise the local health, metrics and recovery workflow. A separate implementation defect was found and corrected during the exercise: the container initially used two Gunicorn workers, allowing in-memory failure state to differ between workers.
