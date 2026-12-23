# Azure Resource Inventory

## Existing Resource

| Resource | Name / Scope | Terraform action | Ownership |
|---|---|---|---|
| Resource Group | `RG-Birlasoft09` | Reuse by data source; do not recreate or delete | Existing subscription resource |

## Phase 2 Resources

| Resource | Proposed name | Azure type | Purpose |
|---|---|---|---|
| Virtual Network | `vnet-sanjai-dev` | `Microsoft.Network/virtualNetworks` | Private network address space |
| Subnet | `snet-app-dev` | `Microsoft.Network/virtualNetworks/subnets` | VM application subnet |
| Network Security Group | `nsg-sanjai-dev` | `Microsoft.Network/networkSecurityGroups` | Inbound and outbound traffic policy |
| Public IP | `pip-sanjai-dev` | `Microsoft.Network/publicIPAddresses` | Initial VM address |
| Network Interface | `nic-sanjai-dev` | `Microsoft.Network/networkInterfaces` | Connect VM to subnet and public IP |
| Linux Virtual Machine | `vm-sanjai-dev` | `Microsoft.Compute/virtualMachines` | Docker host and application workload |
| Managed Identity | VM system-assigned identity | `Microsoft.ManagedIdentity/userAssignedIdentities` / VM identity | Future Azure API and secret access |
| OS Disk | Managed by VM | `Microsoft.Compute/disks` | VM operating system storage |

## Optional Later Resources

| Resource | Purpose | Add when |
|---|---|---|
| Log Analytics Workspace | Central logs and Azure Monitor queries | Log retention and alerting are required |
| Azure Storage Account | Backups or artifacts | A defined storage workload is needed |
| Azure Key Vault | Central secrets and certificates | Application secrets replace VM-local configuration |
| Azure Application Gateway or Load Balancer | TLS termination or availability scaling | A production access layer is required |

## Naming Convention

Use: `<resource-type>-<team>-<environment>[-<instance>]`

Examples:

- `rg-sanjai-dev` is a proposed name only when a resource group is created.
- `vnet-sanjai-dev`
- `nsg-sanjai-dev`
- `vm-sanjai-dev`

Azure resource names that have global constraints, such as storage accounts, require lowercase alphanumeric names. The VM name and tags use `team=sanjai` and `environment=dev`.

## Required Tags

| Tag | Value |
|---|---|
| `project` | `greengrid-energy` |
| `team` | `sanjai` |
| `environment` | `dev` |
| `managed_by` | `terraform` |
| `phase` | `phase-2-infrastructure` |

## Resource Scope

Terraform must operate only within `RG-Birlasoft09` for this project. It must not discover, modify, or destroy unrelated resources in the resource group or subscription.
