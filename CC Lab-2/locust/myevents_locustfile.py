from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def my_events(self):
        # IMPORTANT: use a valid user (SRN)
        self.client.get("/my-events?user=PES1UG23CS658")
