# GreenGrid AWS Terraform

This directory contains the AWS infrastructure implementation. It does not deploy resources until an AWS account is configured and an explicit deployment approval is provided.

## State bootstrap

Create the encrypted S3 state bucket and DynamoDB lock table from the bootstrap directory:

```bash
cd aws/terraform/bootstrap
terraform init
terraform plan
# Apply only after explicit AWS deployment approval.
terraform apply
```

Then initialize the main configuration with the resulting outputs:

```bash
cd ..
terraform init \
  -backend-config="bucket=<state-bucket-name>" \
  -backend-config="key=greengrid/development/terraform.tfstate" \
  -backend-config="region=ap-south-1" \
  -backend-config="encrypt=true" \
  -backend-config="use_lockfile=true"
```

Never commit `terraform.tfvars`, state files, plan files, or private SSH keys.

## Main configuration

Copy the example variables and replace the SSH source CIDR:

```bash
cp terraform.tfvars.example terraform.tfvars
terraform fmt -recursive
terraform validate
terraform plan -var-file=terraform.tfvars
```

The EC2 host uses a cost-conscious `t3.micro`, a 20-GiB encrypted gp3 volume, Ubuntu 24.04 LTS, an EC2 instance profile, and restricted SSH access.

## Temporary IAM-free demo

Set `enable_ec2_iam_profile = false` in `terraform.tfvars` to omit the EC2 IAM role and instance profile. The existing IAM module remains intact and can be activated later by changing the value to `true` after the required IAM permissions are confirmed.

The demo plan should create only the EC2 instance and must show no replacements or destroys for the existing VPC, subnets, route tables, internet gateway, security group, or SSH key pair.

## Naming

AWS resource names use the mandatory `sanjaipk` prefix and are tagged with:

- `Project = GreenGrid-Energy`
- `Owner = sanjaipk`
- `ManagedBy = Terraform`
- `Environment = Development`
