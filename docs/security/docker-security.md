# Docker Security

## Container Controls

- Python 3.10 slim base image.
- Dedicated `greengrid` non-root user.
- Gunicorn process.
- Read-only container root filesystem.
- `/tmp` provided as a 16 MiB tmpfs.
- All Linux capabilities dropped.
- `no-new-privileges` enabled.
- CPU and memory limits configured.
- Compose health check uses `/health`.
- `unless-stopped` restart policy.
- Failure simulation disabled by default.

## Image Contents

The `.dockerignore` excludes Git, virtual environments, caches, logs, environment files, Terraform state/plan files and SSH material.

## Network Exposure

Port 5000 is bound on host port 5000 for local use. Future Azure deployment requires a reverse proxy/TLS decision and NSG restrictions.

## Verification

```bash
docker compose config
docker compose build
docker compose up -d
docker compose exec greengrid-app id
docker compose exec greengrid-app python -c "import os; print(os.getuid())"
docker compose ps
```

A container UID other than 0 is expected.
