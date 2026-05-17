import faust
import joblib

app = faust.App(
    "bike-stream-processor-v2",
    broker="kafka://localhost:9092",
    value_serializer="json"
)

raw_topic = app.topic("raw-data")
predictions_topic = app.topic("predictions")

model = joblib.load("bike_model.pkl")
features = joblib.load("features.pkl")

@app.agent(raw_topic)
async def process(stream):
    async for event in stream:
        input_features = [[event[feature] for feature in features]]
        prediction = model.predict(input_features)[0]

        result = {
            "hour": event.get("hr"),
            "actual_count": event.get("cnt"),
            "predicted_count": round(float(prediction), 2)
        }

        await predictions_topic.send(value=result)
        print("Prediction sent:", result)