# Static review fixture only. No backend or deployment configuration.
resource "azurerm_storage_account" "evidence" {
  name                            = "demoevidenceexample"
  resource_group_name             = "demo"
  location                        = "eastus"
  account_tier                    = "Standard"
  account_replication_type        = "LRS"
  min_tls_version                 = "TLS1_2"
  https_traffic_only_enabled      = true
  public_network_access_enabled   = false
  allow_nested_items_to_be_public = false
  shared_access_key_enabled       = false
}
