"""
Simulated producer that sends sample JSON alerts to Kafka topic
"""
import json
import time
from kafka import KafkaProducer
from utils import sample_alert_generator
from config import KAFKA_BOOTSTRAP, KAFKA_TOPIC

def run():
    producer = KafkaProducer(bootstrap_servers=KAFKA_BOOTSTRAP,
                             value_serializer=lambda v: json.dumps(v).encode('utf-8'))
    print("Producer connected to", KAFKA_BOOTSTRAP)
    try:
        while True:
            alert = sample_alert_generator()
            producer.send(KAFKA_TOPIC, alert)
            print("Sent alert:", alert['id'], alert['type'], alert['location']['city'])
            time.sleep(2)  # produce every 2 seconds
    except KeyboardInterrupt:
        print("Producer stopped.")

if __name__ == "__main__":
    run()
