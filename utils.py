import json
import time
from datetime import datetime
import random

def sample_alert_generator():
    # sample types
    types = ["earthquake", "flood", "wildfire", "storm", "landslide"]
    locations = [
        {"lat": 28.7041, "lon": 77.1025, "city": "Delhi"},
        {"lat": 19.0760, "lon": 72.8777, "city": "Mumbai"},
        {"lat": 13.0827, "lon": 80.2707, "city": "Chennai"},
        {"lat": 22.5726, "lon": 88.3639, "city": "Kolkata"}
    ]
    alert = {
        "id": int(time.time() * 1000),
        "type": random.choice(types),
        "magnitude": round(random.uniform(2.0, 8.5), 1),
        "text": "simulated alert message",
        "timestamp": datetime.utcnow().isoformat(),
        "location": random.choice(locations)
    }
    return alert
