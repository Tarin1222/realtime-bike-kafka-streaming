from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "predictions",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda m: json.loads(m.decode("utf-8")),
    auto_offset_reset="earliest",
    group_id="prediction-consumer"
)

print("Listening for predictions...")

for message in consumer:
    print("Prediction received:", message.value)