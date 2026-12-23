# Secrets Management

## Current State

- SSH private keys remain outside the repository.
- Terraform state and private variable files are ignored.
- `.env` and environment variants are ignored.
- GitHub release uses the repository-provided `GITHUB_TOKEN` for GHCR, not a stored secret.
- Azure subscription and tenant values are represented as configuration and must not be printed or committed in local private files.

## GitHub Actions

Future Azure OIDC federation should be preferred over long-lived service-principal credentials. GitHub Actions should receive only repository or environment secrets explicitly required for deployment.

## Grafana

Grafana administrator credentials remain outside repository configuration. Do not copy passwords or API keys into provisioning YAML.

## Rotation

If an actual secret is found in Git history, rotate it immediately. Repository history should not be rewritten without explicit approval and a documented migration plan.
