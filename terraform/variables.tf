variable "network_name" {
  description = "Name of the Docker network for the student application"
  type        = string
  default     = "student-management-network"
}

variable "volume_name" {
  description = "Name of the Docker volume for persistent student data"
  type        = string
  default     = "student-management-data"
}
