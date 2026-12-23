# GreenGrid Energy

GreenGrid Energy is a solo-developer capstone project for monitoring a portfolio of solar facilities from a secure Azure operations portal.

## Implementation Status

- Phase 1: Architecture and infrastructure planning completed
- Phase 2: Terraform implementation and planning completed; deployment pending
- Phase 3: Ansible development and local validation completed; Azure VM integration pending
- Phase 4: Solar operations portal application development completed
- Phase 5: Docker and CI/CD development completed locally
- Phase 6: Prometheus and Grafana observability implemented locally; Azure integration pending

## Documentation

- [Architecture](docs/architecture.md)
- [Azure resource inventory](docs/resource-inventory.md)
- [Network design](docs/network.md)
- [Security design](docs/security.md)
- [Cost estimate](docs/cost-estimate.md)
- [Ansible implementation](ansible/README.md)
- [Phase 4 application](PHASE4_README.md)
- [Phase 5 Docker and CI/CD](PHASE5_README.md)
- [Phase 6 monitoring](docs/monitoring/README.md)
- [Phase 7 security audit](docs/security/security-audit.md)
- [Production readiness](docs/operations/production-readiness.md)
- [Backup and recovery](docs/operations/backup-recovery.md)

## Repository Rules

- Do not commit Azure credentials or private keys.
- Do not commit Terraform state or private `terraform.tfvars` files.
- Use the personal repository `sanjaiikumarpk/GreenGrid-Energy` for implementation history.
- Apply infrastructure only after reviewing a Terraform plan.
