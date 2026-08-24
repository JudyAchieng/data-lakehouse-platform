output "resource_group_name" {
  description = "The name of the resource group"
  value       = data.azurerm_resource_group.lakehouse.name
}

output "storage_account_name" {
  description = "The name of the storage account"
  value       = azurerm_storage_account.lake.name
}

output "storage_account_id" {
  description = "Resource ID of the ADLS Gen2 Storage Account"
  value       = azurerm_storage_account.lake.id
}

output "bronze_container_name" {
  description = "The name of the bronze container"
  value       = azurerm_storage_container.bronze.name
}

output "storage_account_dfs_endpoint" {
  description = "ADLS Gen2 DFS endpoint"
  value       = azurerm_storage_account.lake.primary_dfs_endpoint
}