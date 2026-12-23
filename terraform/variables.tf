variable "subscription_id" {
  description = "Azure subscription that owns the existing resource group."
  type        = string
  sensitive   = true

  validation {
    condition     = can(regex("^[0-9a-fA-F-]{36}$", var.subscription_id))
    error_message = "subscription_id must be a 36-character UUID."
  }
}

variable "tenant_id" {
  description = "Microsoft Entra tenant associated with the subscription."
  type        = string

  validation {
    condition     = can(regex("^[0-9a-fA-F-]{36}$", var.tenant_id))
    error_message = "tenant_id must be a 36-character UUID."
  }
}

variable "resource_group_name" {
  description = "Existing Azure resource group to integrate; Terraform will not create or delete it."
  type        = string
  default     = "RG-Birlasoft09"
}

variable "location" {
  description = "Azure region for project resources."
  type        = string
  default     = "Central India"
}

variable "environment" {
  description = "Deployment environment name."
  type        = string
  default     = "dev"
}

variable "team" {
  description = "Owner or team identifier used in names and tags."
  type        = string
  default     = "sanjai"
}

variable "admin_username" {
  description = "Administrative Linux account created on the VM."
  type        = string
  default     = "azureadmin"
}

variable "vm_size" {
  description = "Azure Linux VM size."
  type        = string
  default     = "Standard_B2s"
}

variable "ssh_public_key_file" {
  description = "Path to the SSH public key file. The private key must remain outside the repository."
  type        = string
  default     = "../greengrid_azure.pub"

  validation {
    condition     = fileexists(var.ssh_public_key_file)
    error_message = "ssh_public_key_file must point to an existing public-key file."
  }
}

variable "ssh_allowed_cidr" {
  description = "Approved source CIDR allowed to reach SSH port 22."
  type        = string

  validation {
    condition     = can(cidrhost(var.ssh_allowed_cidr, 0)) && can(cidrnetmask(var.ssh_allowed_cidr))
    error_message = "ssh_allowed_cidr must be a valid IPv4 CIDR."
  }

  validation {
    condition     = var.ssh_allowed_cidr != "0.0.0.0/0"
    error_message = "Unrestricted SSH access is prohibited."
  }
}
