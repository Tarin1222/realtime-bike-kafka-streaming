from kafka import KafkaProducer
import pandas as pd
import json
import time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

df = pd.read_csv("hour.csv")

for _, row in df.iterrows():
    event = row.to_dict()

    producer.send("raw-data", event)
    producer.flush()

    print("Sent to raw-data:", event)
    time.sleep(1)