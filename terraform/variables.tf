variable "resource_group_name" {
  description = "The name of the resource group in which to create the resources."
  type        = string
  default     = "databricks-training-rg"
}

variable "storage_account_name" {
  description = "The name of the storage account to be created."
  type        = string
}

variable "bronze_container_name" {
  description = "The name of the bronze container to be created."
  type        = string
  default     = "bronze"
}