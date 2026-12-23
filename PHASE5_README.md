# Phase 5 – Docker and CI/CD

## Status

**Phase 5 – Docker and CI/CD Development Completed Locally; Azure Deployment Pending.**

## Docker Architecture

The image uses `python:3.10-slim`, installs pinned Python dependencies, copies the Flask application and runs it through Gunicorn. The process runs as a dedicated non-root system user. Application logs are emitted through stdout and stderr for Docker log collection.

## Dockerfile

The Dockerfile:

- Uses the supported Python 3.10 base image.
- Disables bytecode generation and forces unbuffered Python output.
- Installs dependencies before copying application source for better cache reuse.
- Copies only `app/` and `run.py` into the image.
- Creates and switches to a dedicated `greengrid` user.
- Exposes port 5000.
- Runs Gunicorn with two workers.

## Docker Ignore

`.dockerignore` prevents Git history, virtual environments, caches, environment files, logs, Terraform state/plan files, SSH material and local-only prompt files from entering the build context or image.

## Local Commands

```bash
cd /root/GreenGrid-Energy
docker compose config
docker compose build
docker compose up -d
docker compose ps
docker compose logs --tail=100 greengrid-app
curl -fsS http://127.0.0.1:5000/health
curl -fsS http://127.0.0.1:5000/version
curl -fsS http://127.0.0.1:5000/api/facilities
curl -fsS http://127.0.0.1:5000/api/summary
docker compose down
```

Do not use `docker compose down -v`; no persistent volumes are currently configured.

## Local Validation Record

- Docker Compose configuration: Passed
- Docker image build: Passed
- Container startup: Passed
- Container health: Passed; status reported `healthy`
- Health endpoint: Passed
- Summary API: Passed with 3 facilities, 1250 kW capacity, 690 kW generation and 1 offline facility
- Browser dashboard: Passed in the local container on port 5000
- Non-root process: Passed; container UID 100, user `greengrid`
- Restart policy: `unless-stopped`
- Python tests: 11 passed
- Workflow YAML parsing: Passed for CI, Docker build and release workflows
- GHCR publication: Pending; no repository workflow or credentials were tested from GitHub
- Azure deployment: Pending

## Container Verification

Use Docker to confirm the running process identity:

```bash
docker compose exec greengrid-app id
docker compose exec greengrid-app python -c "import os; print(os.getuid())"
```

The user must not report UID 0 or be named `root`.

## GitHub Actions

Three workflows are prepared:

- `ci.yml`: pytest validation on pushes and pull requests.
- `docker-build.yml`: Docker Buildx build validation for trusted and pull-request events.
- `release.yml`: trusted branch/tag GHCR publication using `GITHUB_TOKEN`.

## GHCR

GHCR package publishing uses repository permissions and the GitHub-provided `GITHUB_TOKEN`. Package visibility and repository settings may require manual configuration in GitHub. No credentials are stored in the repository.

## Security

- Non-root container process
- No privileged mode
- No SSH private key or `.env` copied
- Failure simulation disabled
- Least-privilege workflow permissions
- GHCR publishing only for trusted events
- Health endpoint used for container health checks

## Azure Deployment

Azure infrastructure deployment remains pending. No VM IP, Azure credentials or OIDC configuration are invented. Future deployment should use GitHub Actions OIDC after the Azure infrastructure is deployed and reviewed.
