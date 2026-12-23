# CI/CD Security

## Existing Controls

- Pull requests target `develop`.
- CI and Docker build workflows have `contents: read` permissions.
- Release workflow has `packages: write` only for package publishing.
- Concurrency limits prevent duplicate CI runs.
- Workflow jobs have timeouts.
- GHCR publishing is tag/manual-event based and uses `GITHUB_TOKEN`.

## Added Checks

CI now installs and runs:

- `pip-audit` for Python dependency vulnerabilities.
- `bandit` for Python source findings.
- `pytest` for application regressions.

## Container Scanning

Trivy is not currently installed in the local environment. Container image vulnerability scanning remains pending implementation or may be added to GitHub Actions after the scanner is approved.

## Branch Protection Recommendations

- Require pull requests into `develop` and `main`.
- Require CI and Docker build workflows.
- Prevent force pushes to protected branches.
- Require at least one human review for release and Azure workflows.
- Restrict GHCR package publication and tag creation.
