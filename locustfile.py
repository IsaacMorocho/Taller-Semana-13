from locust import HttpUser, between, task


class SeleccionesUser(HttpUser):
    wait_time = between(1, 3)

    @task(3)
    def ver_inicio(self):
        self.client.get("/")

    @task(2)
    def ver_selecciones(self):
        self.client.get("/api/selecciones")

    @task(1)
    def ver_salud(self):
        self.client.get("/health")
