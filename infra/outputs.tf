output "app_url" {
  description = "URL de SentimentAI en staging"
  value       = "http://localhost:${var.app_port}"
}

output "container_name" {
  description = "Nom du conteneur staging"
  value       = docker_container.sentiment_staging.name
}

output "network_name" {
  description = "Nom du reseau Docker"
  value       = docker_network.cicd.name
}

output "prometheus_url" {
  description = "URL Prometheus"
  value       = "http://localhost:9090"
}

output "grafana_url" {
  description = "URL Grafana"
  value       = "http://localhost:3000"
}
