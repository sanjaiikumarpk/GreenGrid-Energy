output "vpc_id" {
  description = "GreenGrid VPC ID."
  value       = module.vpc.vpc_id
}

output "public_subnet_id" {
  description = "Public subnet ID."
  value       = module.vpc.public_subnet_id
}

output "private_subnet_id" {
  description = "Private subnet ID."
  value       = module.vpc.private_subnet_id
}

output "security_group_id" {
  description = "GreenGrid EC2 security group ID."
  value       = module.vpc.security_group_id
}

output "ec2_instance_id" {
  description = "GreenGrid EC2 instance ID."
  value       = module.ec2.instance_id
}

output "ec2_public_ip" {
  description = "GreenGrid EC2 public IP address."
  value       = module.ec2.public_ip
}

output "ssh_command" {
  description = "SSH command template for the Ubuntu EC2 host."
  value       = "ssh -i ~/.ssh/greengrid_aws ubuntu@${module.ec2.public_ip}"
}

output "iam_instance_profile_name" {
  description = "EC2 instance profile name."
  value       = var.enable_ec2_iam_profile ? try(module.iam[0].instance_profile_name, null) : null
}
