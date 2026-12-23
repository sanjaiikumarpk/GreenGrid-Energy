# Phase 2 Terraform

This directory provisions the GreenGrid Energy Azure infrastructure defined in Phase 1. It reuses the existing `RG-Birlasoft09` resource group and does not create or delete that resource group.

## Resources

- Azure virtual network: `10.40.0.0/16`
- Application subnet: `10.40.1.0/24`
- Network security group with SSH allowed only from `103.178.166.152/32`
- Standard static public IP
- Network interface
- Ubuntu 22.04 LTS Linux VM with `Standard_B2s`
- System-assigned Managed Identity

No application HTTP/HTTPS rule is added until the application deployment phase defines the required listener and TLS design.

## Authentication

Authenticate with Azure CLI before Terraform initialization:

```bash
az login
az account set --subscription "44d80e79-9051-4a78-b819-ed7e1db15997"
az account show --output table
az group show --name "RG-Birlasoft09" --output table
```

## Private Configuration

Create an ignored local `terraform.tfvars` from the example:

```bash
cp terraform/terraform.tfvars.example terraform/terraform.tfvars
```

For the real local value, replace the subscription and tenant placeholders while preserving the public SSH CIDR and public key path (`../greengrid_azure.pub` because Terraform runs from this directory).

Never place private keys or Terraform state in Git.

## State Management

This initial implementation uses Terraform local state for the phase gate. Before production use, migrate state to an encrypted private Azure Storage backend with locking, versioning, soft delete, and least-privilege access. Do not commit state or backend credentials.

## Validate

```bash
cd terraform
terraform fmt -recursive
terraform init
terraform validate
terraform plan -var-file=terraform.tfvars -out=phase2.tfplan
```

Do not run `terraform apply` until the saved plan has been reviewed and deployment explicitly approved.
