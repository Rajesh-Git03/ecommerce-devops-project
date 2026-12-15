
output "namespace_name" {
  value = kubernetes_namespace_v1.ecommerce.metadata[0].name
}

output "namespace_id" {
  value = kubernetes_namespace_v1.ecommerce.id
}
