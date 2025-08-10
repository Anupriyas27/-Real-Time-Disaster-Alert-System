# Real-Time Disaster Alert System

A demo project that simulates ingestion of multi-source disaster alerts into Apache Kafka, processes them with Spark Streaming, classifies severity via a simple ML model, and exposes data through a Flask API with a React frontend.

## Features
- Kafka-based ingestion for simulated alerts
- Spark Structured Streaming consumer that enriches and classifies alerts
- Flask backend serves processed alerts & stores history in SQLite
- Minimal React frontend to view live alerts
- Docker Compose spins up Kafka & Zookeeper

## Prerequisites
- Docker & Docker Compose
- Python 3.8+
- Java (required by Spark) for running spark job locally

## Quick start (local/demo)
1. Build and start Kafka stack:
   ```
   docker-compose up -d
   ```
2. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Train the toy model (creates `models/disaster_model.pkl`):
   ```
   python backend/ai_train.py
   ```
4. Start the Flask backend:
   ```
   python backend/app.py
   ```
5. Start the Kafka producer (simulated alerts):
   ```
   python backend/kafka_producer.py
   ```
6. Start Spark processor (in local machine):
   ```
   python backend/spark_processor.py
   ```
7. Start frontend:
   ```
   cd frontend
   npm install
   npm start
   ```

Visit `http://localhost:5000/alerts` to see API; frontend runs on `http://localhost:3000`.

Note: This is a demo; for production use managed services, secure credentials, and proper infra.
