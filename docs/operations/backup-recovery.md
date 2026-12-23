# Backup and Disaster Recovery

## Existing Data

The application currently uses synthetic JSON data and has no database or persistent application volume. Therefore, automatic application backup infrastructure does not exist.

## What Requires Backup

- `app/data/facilities.json`
- Dockerfile and Compose configuration
- Prometheus configuration and alert rules
- Grafana dashboard JSON and provisioning files
- Git-backed source, infrastructure and incident documentation
- Terraform variable examples, excluding private values

## Practical Local Backup

```bash
mkdir -p backups/greengrid
cp app/data/facilities.json backups/greengrid/facilities.json
cp -a monitoring backups/greengrid/monitoring
cp docker-compose.yml Dockerfile backups/greengrid/
cp -a docs backups/greengrid/docs
```

Store backups outside the repository and restrict access. Do not copy private keys or `.env` files into a general backup.

## Recovery Verification

- Restore source and synthetic data.
- Build the known-good image.
- Start Compose.
- Verify `/health`.
- Verify `/api/summary`.
- Verify Prometheus target and metrics.

## Retention

Use a short local retention for synthetic data unless an operational database is introduced. Production retention requires Azure Storage, Key Vault and lifecycle policy decisions.
