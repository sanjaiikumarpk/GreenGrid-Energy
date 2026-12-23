# GreenGrid Energy Security Design

## Security Principles

- Least privilege for Azure identities and VM access.
- SSH restricted to an explicitly approved public source CIDR.
- SSH key authentication and password authentication disabled.
- No credentials or Terraform state committed to Git.
- Managed identity used for Azure service access after application integration is required.
- Explicit review of Terraform plans before every apply.
- Minimal public network exposure and public services protected before production use.

## Identity and Access

| Identity | Initial privilege | Notes |
|---|---|---|
| Azure administrator | Subscription or resource-group role for deployment | Do not use or store an administrator credential in the repository |
| GitHub Actions identity | Federated OIDC principal | Add only in Phase 5 with minimum resource-group scope |
| VM system-assigned managed identity | No role assignments initially | Add narrow roles only for specific Azure resources used by the application |
| VM login | `azureadmin` using Ed25519 public key | Private key remains on the local workstation or secure agent |

## SSH Security

- The `ssh_public_key` variable contains the public key only.
- The private key never belongs in the repository or Terraform variables.
- `ssh_allowed_cidr` must contain the administrator's approved public IP prefix.
- The VM NSG and host firewall must both enforce the source restriction.
- Root login and password login must be disabled in Ansible configuration.

## Secret Handling

The repository must ignore:

- `terraform.tfvars`
- `*.tfstate` and `*.tfstate.*`
- Terraform plan files
- `.terraform/`
- `.env` and private environment files
- SSH private keys
- TLS private keys
- API tokens and service principal values

GitHub Actions secrets or OIDC will be preferred. Local credentials should use Azure CLI login or environment variables outside the repository.

## Storage Security

No Azure Storage account is required for the initial VM deployment. If storage is added later:

- HTTPS-only traffic must be required.
- Public blob access must be disabled unless explicitly approved.
- Shared keys or SAS tokens must not be embedded in source code.
- Managed identity or Azure RBAC should be used for access.
- Infrastructure state must use encrypted remote state with access controls.

## Terraform State

Phase 2 must establish secure remote state. Terraform state can contain sensitive values, resource IDs and configuration data. The repository must never store state. A suitable design is an Azure Storage account with:

- A private blob container.
- HTTPS-only access.
- Storage resource access controlled separately from application resources.
- Versioning and soft delete where practical.
- A state blob lock to prevent concurrent writes.

Exact storage account configuration will be implemented and reviewed in Phase 2.

## Container Security

- Use an explicit supported Python base image.
- Run the application as a non-root user.
- Pin dependency versions.
- Avoid secrets in Docker build arguments or image layers.
- Limit container capabilities and resources.
- Use a private registry or approved public registry in later deployment stages.

## Security Verification

Before apply:

1. Review `terraform validate` and `terraform plan` output.
2. Confirm the subscription ID and resource group.
3. Confirm no unrelated resources are included in the plan.
4. Confirm the SSH CIDR is specific and approved.
5. Confirm private values are excluded from Git.

Before production promotion:

1. Confirm HTTPS is used.
2. Confirm monitoring ports are not public.
3. Confirm no password authentication.
4. Confirm backup and recovery coverage.
5. Complete rollback and incident procedure review.
