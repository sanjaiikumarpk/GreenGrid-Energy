output "instance_id" {
  value = aws_instance.greengrid.id
}

output "public_ip" {
  value = aws_instance.greengrid.public_ip
}
