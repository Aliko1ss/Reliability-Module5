
from locust import HttpUser, task, between


class OMSUser(HttpUser):
    wait_time = between(1, 2)

    @task(3)
    def health_check(self):
        with self.client.get("/health", catch_response=True) as response:
            if response.status_code != 200:
                response.failure("Health-check failed")
            elif response.json().get("status") != "healthy":
                response.failure("Service is unhealthy")

    @task(2)
    def get_orders(self):
        with self.client.get("/orders", catch_response=True) as response:
            if response.status_code != 200:
                response.failure("Cannot get orders")
            elif not isinstance(response.json(), list):
                response.failure("Invalid orders response")
