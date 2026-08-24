#Reference the existing resource group
data "azurerm_resource_group" "lakehouse" {
  name = var.resource_group_name
}

#ADLS Gen2 Storage Account
resource "azurerm_storage_account" "lake" {
  name                     = var.storage_account_name
  resource_group_name      = data.azurerm_resource_group.lakehouse.name
  location                 = data.azurerm_resource_group.lakehouse.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
  is_hns_enabled           = true
  min_tls_version          = "TLS1_2"

}

#Bronze Container
resource "azurerm_storage_container" "bronze" {
  name                  = var.bronze_container_name
  storage_account_name    = azurerm_storage_account.lake.name
  container_access_type = "private"
}