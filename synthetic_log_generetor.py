import json
import random
from datetime import datetime, timedelta

random.seed(42)

USERS = ["ayesha", "bilal", "ahmad", "usman", "zainab"]
IPS = ["192.168.1.10", "192.168.1.25", "10.0.0.5", "203.0.113.7"]

def make_event(time, user, ip, action, status, path):
    return {
        "timestamp": time.isoformat(),
        "user": user,
        "source_ip": ip,
        "action": action,
        "status": status,
        "path": path,
    }

def generate(count=100):
    events = []
    start = datetime(2026, 12, 18, 9, 0, 0)

    for i in range(count):
        time = start + timedelta(minutes=i * 2)
        user = random.choice(USERS)
        ip = random.choice(IPS)
        roll = random.random()

        if roll < 0.70:
            event = make_event(time, user, ip, "login", "success", "/api/login")
        elif roll < 0.90:
            event = make_event(time, user, "203.0.113.7", "login", "failed", "/api/login")
        else:
            other_id = random.randint(1000, 9999)
            event = make_event(time, user, ip, "idor_probe", "blocked",
                               f"/api/users/{other_id}/profile")

        events.append(event)

    return events

if __name__ == "__main__":
    for event in generate():
        print(json.dumps(event))
