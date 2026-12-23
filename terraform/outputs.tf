output "resource_group_name" {
  description = "Existing resource group used by the project."
  value       = data.azurerm_resource_group.project.name
}

output "virtual_network_id" {
  description = "Resource ID of the GreenGrid virtual network."
  value       = azurerm_virtual_network.main.id
}

output "subnet_id" {
  description = "Resource ID of the application subnet."
  value       = azurerm_subnet.app.id
}

output "public_ip_address" {
  description = "Public IP address assigned to the Linux VM."
  value       = azurerm_public_ip.vm.ip_address
}

output "vm_id" {
  description = "Resource ID of the Linux virtual machine."
  value       = azurerm_linux_virtual_machine.main.id
}

output "vm_identity_principal_id" {
  description = "System-assigned Managed Identity principal ID."
  value       = azurerm_linux_virtual_machine.main.identity[0].principal_id
}

output "ssh_command" {
  description = "SSH command template for the deployed VM."
  value       = "ssh -i ~/.ssh/greengrid_azure ${var.admin_username}@${azurerm_public_ip.vm.ip_address}"
}
