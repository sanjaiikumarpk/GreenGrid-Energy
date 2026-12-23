# GreenGrid Security Audit

## Scope

The audit covers tracked application, Docker, Terraform, Ansible, GitHub Actions and monitoring configuration in the local repository.

## Findings

| Severity | Finding | Affected component | Remediation |
|---|---|---|---|
| Medium | HTTP security headers were not configured | Flask application | Remediated with CSP, frame, MIME, referrer and permissions headers |
| Medium | No explicit request body limit | Flask application | Remediated with configurable 64 KiB default |
| Medium | Container Compose exposed no resource limits or capability restrictions | Docker Compose | Remediated with limits, read-only root, tmpfs, dropped capabilities and no-new-privileges |
| Medium | Python dependencies had known vulnerabilities | Flask and pytest | Remediated by upgrading Flask to 3.1.3 and pytest to 9.0.3 |
| Medium | CI lacked dependency and source security scans | GitHub Actions CI | Remediated with pip-audit and Bandit |
| Low | Container metrics exporter was not implemented | Infrastructure dashboard | Pending; requires an approved cAdvisor or equivalent exporter |
| Low | Public dashboard/health port remains exposed on host | Docker Compose | Pending design; suitable for local use, requires Azure NSG and reverse proxy decisions |
| Low | GHCR workflow is prepared but not verified | GitHub Actions release | Pending repository package permissions and manual authorization |
| Low | Azure resources are not deployed | Terraform and Azure | Pending explicit deployment approval |

## Secret Review

No private key, Terraform state, `.env`, password or credential value is tracked. `GITHUB_TOKEN` is referenced only through GitHub Actions metadata. The public SSH key is not a secret and private inventory settings remain ignored.

## Residual Risk

Automated tools do not prove absence of vulnerabilities. Authentication, TLS termination, a reverse proxy, Azure network controls and external secret-management access remain deployment-dependent.
