import json
import requests
import time
import os

STATE_FILE = "state.json"


def load_endpoints():
    """Load API endpoint configuration"""
    with open("endpoints.json", "r") as file:
        return json.load(file)


def load_previous_state():
    """Load previously saved health states"""
    if not os.path.exists(STATE_FILE):
        return {}
    try:
        with open(STATE_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        # Handles empty state file
        return {}


def save_current_state(state):
    """Save current health states for next run"""
    with open(STATE_FILE, "w") as file:
        json.dump(state, file, indent=2)


def check_health(endpoint):
    """Perform health check for a single endpoint"""
    start_time = time.time()

    try:
        response = requests.get(
            endpoint["url"],
            timeout=endpoint["timeout"]
        )
        latency = int((time.time() - start_time) * 1000)

        if response.status_code == endpoint["expected_status"]:
            return "HEALTHY", latency
        else:
            return "UNHEALTHY", latency

    except requests.exceptions.RequestException:
        latency = int((time.time() - start_time) * 1000)
        return "TIME_OUT", latency
        # return "UNHEALTHY", None


def main():
    endpoints = load_endpoints()
    previous_state = load_previous_state()
    current_state = {}

    for endpoint in endpoints:
        endpoint_id = endpoint["id"]
        status, latency = check_health(endpoint)
        current_state[endpoint_id] = status

        old_status = previous_state.get(endpoint_id)

        if old_status and old_status != status:
            print(
                f"[ALERT] {endpoint_id} changed from "
                f"{old_status} to {status}"
            )

        print(
            f"{endpoint_id} | Status: {status} | "
            f"Latency: {latency} ms"
        )

    save_current_state(current_state)


if __name__ == "__main__":
    main()
