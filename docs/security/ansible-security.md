# Ansible Security Review

## Findings

- SSH host-key checking remains enabled.
- Real inventory is ignored.
- The example inventory points to an external private key path.
- Privilege escalation is limited to roles requiring system changes.
- UFW preserves SSH while applying a deny policy.
- Docker role uses package repository key setup and checks Ubuntu 22.04 or later.

## Validation

All playbooks passed syntax checks in the local environment.

## Recommendations

- Revalidate inventory after Azure VM deployment.
- Use SSH key paths outside the repository.
- Use Ansible Vault only if a real managed secret is introduced.
- Protect vault passwords outside Git.
- Review UFW output before remote execution to avoid accidental lockout.
