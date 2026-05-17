\# Real-Time Bike Sharing Prediction with Apache Kafka



\## Project Overview

This project is a real-time streaming machine learning pipeline using Apache Kafka and Faust.



The producer reads rows from the Bike Sharing dataset and sends each row as a JSON message to the Kafka topic `raw-data` at about one row per second.



The Faust stream processor consumes from `raw-data`, loads a pre-trained Random Forest regression model, predicts the bike rental count, and publishes the result to the Kafka topic `predictions`.



The output consumer reads from `predictions` and prints each prediction live to the console.



\## Dataset

Dataset used: UCI Bike Sharing Dataset



File used:

\- `hour.csv`



Target variable:

\- `cnt` — hourly bike rental count



Features used:

\- season

\- yr

\- mnth

\- hr

\- holiday

\- weekday

\- workingday

\- weathersit

\- temp

\- atemp

\- hum

\- windspeed



\## Streams Library Used

Python + Faust Streaming



Faust is used as the dedicated Streams API. The stream processor defines an agent that listens to the `raw-data` Kafka topic, processes each event, applies the ML model, and sends results to the `predictions` topic.



\## Machine Learning Model

Model used:

\- RandomForestRegressor



Model file:

\- `bike\_model.pkl`



Feature list file:

\- `features.pkl`



Model performance:

\- Mean Absolute Error: 24.90

\- R2 Score: 0.944



\## Kafka Topics

Two Kafka topics are used:



\- `raw-data`

\- `predictions`



\## How to Run



\### 1. Start Kafka Server

Kafka should be running in KRaft mode.



\### 2. Activate Python Environment

```powershell

cd "$env:USERPROFILE\\Downloads\\weather-kafka-project"

.\\venv\\Scripts\\activate


## Video Demo

Video demo link:
https://drive.google.com/file/d/1pWmjzZIKAtqrNZm4zHLKYPbv3e9-v7Yl/view?usp=drive_link
