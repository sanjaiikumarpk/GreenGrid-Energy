# GreenGrid Energy Network Design

## Address Plan

| Network object | Address |
|---|---|
| Virtual network | `10.40.0.0/16` |
| Application subnet | `10.40.1.0/24` |
| Azure-hosted VM IP | Dynamically assigned by Azure subnet DHCP |

The address space must be confirmed as unused before deployment. Adjust it if it overlaps a peered network or an on-premises route.

## Network Flow

```text
Operations client --443/TCP--> Public IP --NIC--> VM application port
Administrator --22/TCP--> Public IP/NIC --> VM
Azure services --HTTPS--> VM managed identity endpoint (when used)
VM --HTTPS--> Azure Monitor or other Azure APIs
```

## NSG Rules

| Priority | Direction | Source | Destination port | Protocol | Action | Purpose |
|---:|---|---|---|---|---|---|
| 100 | Inbound | `203.0.113.10/32` example or actual approved CIDR | `22` | TCP | Allow | Restricted SSH |
| 200 | Inbound | Internet | `80` or `443` | TCP | Allow | Portal access, only if intentionally enabled |
| 4096 | Inbound | `*` | `*` | `*` | Deny | Default explicit deny fallback |

`203.0.113.10/32` is documentation-only example range. Replace it with the actual approved public IP CIDR. If the SSH source is not known, do not deploy an SSH rule until it is confirmed.

## Service Ports

| Service | Internal port | Exposure |
|---|---:|---|
| SSH | 22 | Restricted source CIDR only |
| Portal HTTP | 8080 or 80 behind reverse proxy | Public only when deployment validation requires it |
| Prometheus | 9090 | Private or SSH tunnel only |
| Grafana | 3000 | Private or SSH tunnel only |
| Node/system metrics | 9100 | VM localhost/private subnet only |

## Outbound Connectivity

Outbound access is required initially for Ubuntu package repositories, Docker packages and container images. Azure NSGs should not be configured with an unrestricted inbound rule merely to enable egress. Azure NICs can use platform outbound connectivity for initial bootstrapping, and a production design may add explicit egress controls later.

## Security Boundaries

- SSH is not available from arbitrary internet sources.
- Password authentication must be disabled.
- Root login must be disabled.
- Docker, Prometheus and Grafana ports must not be exposed publicly by default.
- Public application access should use HTTPS and a reverse proxy before production promotion.
- The public IP and VM address should be reviewed after deployment.

## Future Network Expansion

Production growth can add:

- Private application subnet and Azure Bastion.
- Load balancer or Application Gateway.
- Azure Firewall or route-based egress.
- Private endpoints for Storage and Key Vault.
- Separate subnets for application and monitoring tiers.
