# Production Readiness Checklist

## Application

- Complete: health endpoint, JSON errors, logging, security headers
- Complete: 12 pytest tests
- Pending: authentication and TLS if real operational data is introduced

## Security

- Complete: non-root container, secret ignores, SSH restriction review
- Complete: dependency and Python source scan setup
- Pending: container image scan and external secret management

## Infrastructure

- Complete: Terraform formatting and validation
- Complete: Ansible syntax validation
- Pending: Azure deployment and Managed Identity verification

## Monitoring

- Complete: local Prometheus and Grafana configuration
- Complete: alert rules and SLI/SLO documentation
- Pending: cAdvisor/container metrics and Grafana login verification

## CI/CD

- Complete: pytest and Docker build workflows
- Complete: least-privilege read permissions
- Pending: GHCR publication verification

## Operations

- Complete: backup design and incident documentation
- Pending: automated backups and production rollback execution
