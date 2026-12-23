# Phase 4 – Solar Operations Portal

## Status

Phase 4 application development and local testing are implemented. Synthetic facility data is used only for the local capstone portal. Azure deployment and Docker integration remain pending.

## Application

GreenGrid Energy is a Flask dashboard for monitoring three synthetic solar facilities. It calculates capacity, generation and status totals dynamically from `app/data/facilities.json`.

## Local Setup

```bash
cd /root/GreenGrid-Energy
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run.py
```

Open `http://127.0.0.1:5000`.

## Configuration

Copy `.env.example` to `.env` for optional local environment settings. `.env` is ignored by Git.

| Variable | Default | Purpose |
|---|---|---|
| `FLASK_HOST` | `127.0.0.1` | HTTP bind address |
| `FLASK_PORT` | `5000` | HTTP port |
| `FLASK_DEBUG` | `false` | Flask debug mode |
| `LOG_LEVEL` | `INFO` | Python logging level |
| `ENABLE_FAILURE_SIMULATION` | `false` | Allows controlled failure control endpoint |
| `FAILURE_MODE` | `false` | Starts health checks in unhealthy mode |

Debug mode must remain disabled outside local development.

## API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Solar operations dashboard |
| GET | `/api/facilities` | All synthetic facilities |
| GET | `/api/facilities/<id>` | One facility |
| GET | `/api/summary` | Dynamically calculated summary |
| GET | `/health` | Application health |
| GET | `/version` | Application name and version |
| GET | `/metrics` | Prometheus-compatible metrics |
| GET | `/api/failure` | Current controlled failure state |
| POST | `/api/failure` | Set `{"enabled": true}` or `false` |

The failure endpoint is disabled by default. Enable it locally with `ENABLE_FAILURE_SIMULATION=true` only for testing.

## Testing

```bash
.venv/bin/python -m pytest -v
.venv/bin/python -m pytest --cov=app --cov-report=term-missing
```

## API Verification

```bash
curl http://127.0.0.1:5000/health
curl http://127.0.0.1:5000/version
curl http://127.0.0.1:5000/api/facilities
curl http://127.0.0.1:5000/api/summary
curl http://127.0.0.1:5000/metrics
```

## Logging

Application startup, API failures, controlled failure changes and unexpected errors are written to standard output using Python logging. Docker can therefore collect logs later without a host-specific file path.

## Synthetic Data

The portal currently uses the following synthetic values:

- Coimbatore Solar Park: 480 kW of 500 kW, Operational
- Madurai Solar Park: 210 kW of 350 kW, Warning
- Tirunelveli Solar Park: 0 kW of 400 kW, Offline
- Fleet generation: 690 kW
- Installed capacity: 1250 kW

These values do not represent actual measurement data.

## Pending Work

- Docker and Docker Compose
- GitHub Actions CI/CD
- Prometheus and Grafana deployment
- Azure VM integration
- Real authenticated incident controls
