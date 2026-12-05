resource "docker_network" "student_network" {
  name = var.network_name
}

resource "docker_volume" "student_data" {
  name = var.volume_name
}
