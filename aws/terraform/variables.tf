variable "aws_region" {
  description = "AWS region for GreenGrid resources."
  type        = string
  default     = "ap-south-1"
}

variable "aws_profile" {
  description = "Provider-compatible AWS shared-config profile backed by credential_process."
  type        = string
  default     = "terraform-lab"
}

variable "enable_ec2_iam_profile" {
  description = "Whether to create and attach the EC2 IAM role and instance profile."
  type        = bool
  default     = false
}

variable "project" {
  description = "Project identifier."
  type        = string
  default     = "GreenGrid-Energy"

  validation {
    condition     = var.project == "GreenGrid-Energy"
    error_message = "project must be GreenGrid-Energy."
  }
}

variable "environment" {
  description = "Short deployment environment identifier."
  type        = string
  default     = "dev"

  validation {
    condition     = var.environment == "dev"
    error_message = "The initial migration environment must be dev."
  }
}

variable "availability_zone" {
  description = "Availability zone for the development EC2 deployment."
  type        = string
  default     = "ap-south-1a"
}

variable "vpc_cidr" {
  description = "CIDR block for the GreenGrid VPC."
  type        = string
  default     = "10.60.0.0/16"

  validation {
    condition     = can(cidrhost(var.vpc_cidr, 0))
    error_message = "vpc_cidr must be a valid IPv4 CIDR."
  }
}

variable "public_subnet_cidr" {
  description = "Public subnet CIDR."
  type        = string
  default     = "10.60.1.0/24"
}

variable "private_subnet_cidr" {
  description = "Private subnet CIDR."
  type        = string
  default     = "10.60.2.0/24"
}

variable "ssh_allowed_cidr" {
  description = "Single approved IPv4 CIDR allowed to reach SSH."
  type        = string

  validation {
    condition     = can(cidrhost(var.ssh_allowed_cidr, 0))
    error_message = "ssh_allowed_cidr must be a valid IPv4 CIDR."
  }

  validation {
    condition     = var.ssh_allowed_cidr != "0.0.0.0/0"
    error_message = "Unrestricted SSH access is prohibited."
  }
}

variable "app_allowed_cidr" {
  description = "IPv4 CIDR allowed to reach the Flask HTTP port."
  type        = string
  default     = "0.0.0.0/0"

  validation {
    condition     = can(cidrhost(var.app_allowed_cidr, 0))
    error_message = "app_allowed_cidr must be a valid IPv4 CIDR."
  }
}

variable "instance_type" {
  description = "Cost-conscious EC2 instance type."
  type        = string
  default     = "t3.micro"
}

variable "root_volume_size" {
  description = "Root volume size in GiB."
  type        = number
  default     = 20

  validation {
    condition     = var.root_volume_size >= 20 && var.root_volume_size <= 100
    error_message = "root_volume_size must be between 20 and 100 GiB."
  }
}

variable "ssh_public_key_path" {
  description = "Path to the SSH public key. The private key must remain outside the repository."
  type        = string
  default     = "~/.ssh/greengrid_aws.pub"
}
