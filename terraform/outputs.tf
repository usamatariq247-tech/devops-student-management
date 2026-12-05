output "docker_network_name" {
  description = "Created Docker network name"
  value       = docker_network.student_network.name
}

output "docker_volume_name" {
  description = "Created persistent Docker volume name"
  value       = docker_volume.student_data.name
}
