
resource "kubernetes_namespace_v1" "ecommerce" {
  metadata {
    name = "ecommerce"

    labels = {
      environment = "development"
      managed_by  = "terraform"
      project     = "ecommerce"
    }
  }
}
