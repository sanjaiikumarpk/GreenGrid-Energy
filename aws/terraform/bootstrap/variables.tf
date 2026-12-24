variable "aws_region" {
  description = "AWS region for the Terraform state resources."
  type        = string
  default     = "ap-south-1"
}

variable "aws_profile" {
  description = "Provider-compatible AWS shared-config profile backed by credential_process."
  type        = string
  default     = "terraform-lab"
}

variable "state_bucket_prefix" {
  description = "Globally unique prefix for the Terraform state bucket; the account ID is appended."
  type        = string
  default     = "sanjaipk-greengrid-tfstate"
}
