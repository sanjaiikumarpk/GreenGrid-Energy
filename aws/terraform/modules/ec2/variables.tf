variable "ami_id" {
  type = string
}

variable "instance_type" {
  type = string
}

variable "subnet_id" {
  type = string
}

variable "security_group_id" {
  type = string
}

variable "key_name" {
  type = string
}

variable "iam_instance_profile" {
  type     = string
  nullable = true
  default  = null
}

variable "associate_public_ip" {
  type = bool
}

variable "root_volume_size" {
  type = number
}

variable "root_volume_type" {
  type = string
}

variable "availability_zone" {
  type = string
}
