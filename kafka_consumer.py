import json
from kafka import KafkaConsumer
import requests
from config import KAFKA_BOOTSTRAP, KAFKA_TOPIC

FLASK_ENDPOINT = "http://localhost:5000/ingest"

consumer = KafkaConsumer(
    KAFKA_TOPIC,
    bootstrap_servers=KAFKA_BOOTSTRAP,
    auto_offset_reset='latest',
    value_deserializer=lambda m: json.loads(m.decode('utf-8'))
)

print("Kafka consumer started, forwarding messages to Flask ingest endpoint.")
for msg in consumer:
    data = msg.value
    payload = {
        "alert_id": str(data.get("id")),
        "type": data.get("type"),
        "magnitude": data.get("magnitude"),
        "text": data.get("text"),
        "timestamp": data.get("timestamp"),
        "lat": data.get("location", {}).get("lat"),
        "lon": data.get("location", {}).get("lon"),
        "city": data.get("location", {}).get("city"),
    }
    try:
        requests.post(FLASK_ENDPOINT, json=payload, timeout=3)
        print("Forwarded alert", payload["alert_id"])
    except Exception as e:
        print("Forward failed:", e)
