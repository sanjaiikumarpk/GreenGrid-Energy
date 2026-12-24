locals {
  common_tags = {
    Project     = "GreenGrid-Energy"
    Owner       = "sanjaipk"
    ManagedBy   = "Terraform"
    Environment = "Development"
  }
}

module "vpc" {
  source = "./modules/vpc"

  vpc_cidr            = var.vpc_cidr
  public_subnet_cidr  = var.public_subnet_cidr
  private_subnet_cidr = var.private_subnet_cidr
  availability_zone   = var.availability_zone

  ssh_allowed_cidr = var.ssh_allowed_cidr
  app_allowed_cidr = var.app_allowed_cidr
}

module "iam" {
  source = "./modules/iam"
  count  = var.enable_ec2_iam_profile ? 1 : 0
}

resource "aws_key_pair" "greengrid" {
  key_name   = "sanjaipk-greengrid-key"
  public_key = file(pathexpand(var.ssh_public_key_path))

  tags = merge(local.common_tags, {
    Name = "sanjaipk-greengrid-key"
  })
}

data "aws_ami" "ubuntu" {
  most_recent = true
  owners      = ["099720109477"]

  filter {
    name   = "name"
    values = ["ubuntu/images/hvm-ssd-gp3/ubuntu-noble-24.04-amd64-server-*"]
  }

  filter {
    name   = "architecture"
    values = ["x86_64"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }

  filter {
    name   = "state"
    values = ["available"]
  }
}

module "ec2" {
  source = "./modules/ec2"

  ami_id               = data.aws_ami.ubuntu.id
  instance_type        = var.instance_type
  subnet_id            = module.vpc.public_subnet_id
  security_group_id    = module.vpc.security_group_id
  key_name             = aws_key_pair.greengrid.key_name
  iam_instance_profile = var.enable_ec2_iam_profile ? try(module.iam[0].instance_profile_name, null) : null
  associate_public_ip  = true
  root_volume_size     = var.root_volume_size
  root_volume_type     = "gp3"
  availability_zone    = var.availability_zone
}
