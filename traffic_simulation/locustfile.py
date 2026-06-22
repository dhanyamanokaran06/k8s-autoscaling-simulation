import pandas as pd
import os
import random
from locust import HttpUser, task, between

columns = [
    "start_time", "end_time", "job_id",
    "task_id", "machine_id", "status",
    "resource_request_1", "resource_request_2"
]

csv_path = os.path.join(os.path.dirname(__file__), "../data/batch_task.csv")
data = pd.read_csv(csv_path, names=columns, header=None)
data = data.dropna(subset=["start_time", "end_time", "job_id", "task_id", "machine_id"])

class TrafficUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def simulate_batch_job(self):
        row = data.sample(1).iloc[0]

        payload = {
            "start_time": int(row["start_time"]),
            "end_time": int(row["end_time"]),
            "job_id": int(row["job_id"]),
            "task_id": int(row["task_id"]),
            "machine_id": int(row["machine_id"]),
            "resource_request_1": float(row["resource_request_1"]) if pd.notna(row["resource_request_1"]) else 0,
            "resource_request_2": float(row["resource_request_2"]) if pd.notna(row["resource_request_2"]) else 0,
        }

        response = self.client.post("/simulate", json=payload)

        if response.status_code != 200:
            print(f"Request failed: {response.status_code}")

