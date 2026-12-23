# INC-002 – Failed Application Release Rollback

## Status

Simulated local exercise. No Azure or production infrastructure is involved.

## Scenario

A release image fails to provide a healthy `/health` response. The rollback target is the previously built known-good local image `greengrid-energy:phase7-known-good`.

## Detection

1. Run `docker compose ps`.
2. Inspect health and logs:

```bash
docker compose logs --tail=100 greengrid-app
curl -i http://127.0.0.1:5000/health
```

3. Confirm the container is unhealthy or the API does not respond.
4. Review Prometheus `up{job="greengrid_app"}` and `greengrid_application_available`.

## Human Approval

Rollback must not occur until the operator records approval:

- Approved by: `PENDING`
- Approval time: `PENDING`
- Known-good target: `greengrid-energy:phase7-known-good`

## Rollback Procedure

After explicit approval:

```bash
docker image tag greengrid-energy:local greengrid-energy:phase7-known-good
docker compose down
docker compose up -d
docker compose ps
curl -fsS http://127.0.0.1:5000/health
curl -fsS http://127.0.0.1:5000/api/summary
curl -fsS http://127.0.0.1:5000/metrics
```

The example tag command is illustrative; the real known-good image must already exist and be verified before an incident.

## Verification

- Health endpoint returns HTTP 200.
- Docker health status is `healthy`.
- Synthetic summary returns 3 facilities, 1250 kW capacity and 690 kW generation.
- Prometheus target is `UP`.
- `greengrid_application_available` equals 1.
- Grafana continues displaying the local data source.

## Local Exercise Record

A complete automated rollback was not claimed because no independently tagged failed release and known-good release images were built and tested in this Phase 7 pass. The procedure remains a controlled exercise pending human execution.
