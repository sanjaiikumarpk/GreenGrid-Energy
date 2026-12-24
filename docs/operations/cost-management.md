# Cost and FinOps Awareness

## Scope

This document describes cost categories. It does not provide current Azure prices or calculate actual charges.

## Azure VM

- Compute cost depends on VM size, region and uptime.
- `Standard_B1s` is the selected demo VM size and should be deallocated when not needed.
- Disk, public IP and data transfer may continue to cost while compute is stopped.

## Storage

- Managed disk size and type affect monthly cost.
- Remote Terraform state storage is a separate future cost.
- Backup and snapshot retention add storage and transaction charges.

## Monitoring

- Local Prometheus and Grafana do not require Azure service charges in the current local phase.
- Azure Monitor or Log Analytics ingestion and retention may add costs after deployment.

## GHCR

GHCR storage and bandwidth depend on repository plan and package visibility settings.

## Cost Controls

- Tag project resources.
- Stop/deallocate the VM during idle periods.
- Delete test resources only after explicit approval.
- Review Azure Cost Analysis and budgets regularly.
- Avoid public IPs and storage redundancy unless required.
