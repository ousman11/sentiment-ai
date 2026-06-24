variable "docker_host" {
  description = "Socket Docker utilise par Terraform"
  type        = string
  default     = "unix:///var/run/docker.sock"
}

variable "image_tag" {
  description = "Tag de l'image Docker a deployer"
  type        = string
  default     = "latest"
}

variable "app_port" {
  description = "Port expose en staging"
  type        = number
  default     = 8001
}

variable "container_name" {
  description = "Nom du conteneur staging"
  type        = string
  default     = "sentiment-staging"
}

variable "network_name" {
  description = "Nom du reseau Docker partage CI/CD"
  type        = string
  default     = "cicd-network"
}
