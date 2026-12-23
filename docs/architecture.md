# GreenGrid Energy Architecture

## Business Scenario

GreenGrid Energy operates multiple solar facilities and needs a single portal to report generation, targets, facility status, and service health. The initial release is a lightweight operations portal deployed on an Azure Linux VM. It provides a secure administrative access path and can later expand to managed application hosting, databases, and centralized observability.

## Phase 1 Objectives

- Define the Azure target architecture.
- Restrict administrative access to an approved source IP.
- Establish a simple, supportable single-VM deployment.
- Separate infrastructure, application, observability, and security responsibilities.
- Produce a cost and operational baseline before Azure deployment.

## Target Architecture

```mermaid
flowchart LR
    User[Operations User] -->|HTTPS 443| App[Flask or FastAPI Portal]
    Admin[Administrator] -->|SSH allowed CIDR| NSG[Network Security Group]
    NSG --> VM[Ubuntu Linux VM]
    VM --> App

    subgraph Azure Subscription
        subgraph RG-Birlasoft09
            subgraph VNet 10.40.0.0/16
                Subnet[App subnet 10.40.1.0/24]
                VM
            end
            MI[System-Assigned Managed Identity]
            PIP[Public IP]
            PIP --> NIC[Network Interface]
            NIC --> VM
            VM --> MI
        end
        Monitor[Azure Monitor]
        Logs[Log Analytics Workspace]
        Monitor --> Logs
        VM -->|Metrics and logs| Monitor
    end

    subgraph VM Services
        Docker[Docker Engine]
        AppContainer[Portal Container]
        Prometheus[Prometheus]
        Grafana[Grafana]
        App --> AppContainer
        Docker --> AppContainer
        Prometheus --> AppContainer
        Grafana --> Prometheus
    end
```

## Component Decisions

| Component | Purpose | Initial design |
|---|---|---|
| Azure Resource Group | Existing ownership boundary for project resources | Reuse `RG-Birlasoft09`; do not modify unrelated resources |
| Virtual Network | Private address space | `10.40.0.0/16` |
| Subnet | Hosts the VM and network interfaces | `10.40.1.0/24` |
| Network Security Group | Filters inbound and outbound traffic | Allows SSH only from `ssh_allowed_cidr`; allows application HTTP only as needed |
| Public IP | Enables initial portal access | Standard SKU static IP |
| Linux VM | Runs Docker, application, Prometheus, and Grafana | Ubuntu LTS, `Standard_B2s` initially |
| Managed Identity | Provides Azure resource authentication | System-assigned identity for future Azure integrations |
| Azure Monitor | Collects VM and platform telemetry | Metrics and optional VM diagnostics |
| Log Analytics | Central log search and retention | Add in a later cost-controlled phase if required |

## Request Flow

1. An authorized operations user reaches the portal through the public application port.
2. The NSG evaluates inbound traffic before it reaches the VM network interface.
3. Docker receives traffic and forwards it to the portal container.
4. The portal reads synthetic facility data and reports health and metrics.
5. Prometheus scrapes application metrics; Grafana presents operational views.
6. Azure Monitor collects VM and Azure platform telemetry.

## Dependencies

- Azure subscription access and a valid subscription ID.
- Existing `RG-Birlasoft09` resource group.
- An approved public IP CIDR for SSH access.
- An SSH Ed25519 public key.
- Terraform provider authentication through Azure CLI or a CI/CD federated identity.
- Linux package repositories and container image availability.
- DNS and public application access are optional until the portal is deployed.

## Deployment Boundaries

The VM is intentionally treated as a small capstone deployment, not a production-scale pattern. Public IP exposure should remain limited. Phase 5 is responsible for containerization and deployment automation. Phase 6 adds monitoring and incident response. Phase 7 performs hardening and production-readiness review.

## Architecture Risks

| Risk | Mitigation |
|---|---|
| Single VM is a single point of failure | Demonstrate rollback and recovery; consider VM Scale Sets or App Service for production |
| Public SSH exposure | Restrict source CIDR and use SSH key authentication |
| Public application port exposure | Use a firewall, reverse proxy, TLS, and optional Azure access controls after the base deployment |
| VM disk or host failure | Define backup and image/recovery procedures in Phase 7 |
| Secret leakage | Ignore private Terraform values and never commit keys or state |
| Cost drift | Use VM size and resource tags; stop or delete the environment when not in use |

## Sizing Assumption

The `Standard_B2s` VM is the starting estimate for one portal, Prometheus, Grafana, Docker, and low synthetic traffic. It must be validated during Azure deployment and changed only after reviewing performance and cost.
