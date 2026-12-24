# GreenGrid Energy Cost Estimate

## Scope

This estimate covers the proposed Phase 2 infrastructure and should be refreshed with the Azure Pricing Calculator and the deployment's region before an apply. Prices vary by region, currency, discounts, usage and billing account.

## Initial Monthly Estimate

| Resource | Assumption | Estimated monthly cost | Cost control |
|---|---|---:|---|
| Linux VM `Standard_B1s` | One demo VM, expected active 24/7 | Azure region dependent | Stop or deallocate when not used |
| OS managed disk | Standard SSD, small size | Azure region dependent | Use the smallest practical disk; delete with VM |
| Standard static public IP | One address | Azure region dependent | Remove public IP if VM access can use a private path |
| Virtual network and subnet | Single VNet | Usually no base charge | Avoid peering and traffic egress |
| Network security group | One NSG | Usually no base charge | Keep one scoped NSG |
| Azure Monitor / logs | Small non-production workload | Usage dependent | Limit diagnostics and retention |
| Managed identity | Control-plane identity | Usually no direct charge | Use only the required system identity |

No exact currency amount is claimed because actual Azure subscription pricing and region rates are not available in the local workspace.

## Cost Estimates by Operating Pattern

| Pattern | Use case | Cost behavior |
|---|---|---|
| VM running continuously | Development and demonstrations | Highest compute cost |
| VM deallocated overnight or between sessions | Short development cycles | Compute billing pauses; disk and public IP costs may continue |
| VM and public IP deleted after demonstration | Capstone cleanup | Lowest ongoing cost; re-provision via Terraform |

## Cost Variables

- Azure region.
- VM availability and billing rate.
- OS disk size and type.
- Public IP SKU and allocation.
- Data transfer and outbound traffic.
- Log Analytics ingestion and retention.
- Backup and snapshot usage.
- Storage account redundancy and transactions.
- GitHub Actions private or public runner allowance.

## Phase 2 Controls

- Use `Standard_B1s` as the selected demo VM size unless subscription or workload testing requires a change.
- Add required project tags to every billable resource.
- Review `terraform plan` for unexpected public IP, disk or service additions.
- Run Azure Cost Analysis after deployment.
- Deallocate the VM when unattended.
- Delete the resource group only if those resources are exclusively project-owned and the user explicitly approves.

## Production Cost Considerations

A production deployment may add load balancing, availability, backup, logging, storage redundancy, TLS, Azure Bastion and high-availability compute. Each addition requires a separate cost and architecture approval.

## Cleanup Procedure

Before destructive cleanup:

1. Export required evidence and incident documents.
2. Confirm no unrelated resources use the public IP or network interfaces.
3. Run `terraform plan -destroy`.
4. Review the destroy plan with the resource list.
5. Obtain explicit approval for resource deletion.
6. Run `terraform destroy` only from the intended environment and state.
