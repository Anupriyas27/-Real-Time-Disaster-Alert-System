"""
Spark Structured Streaming that reads from Kafka topic, enriches alerts, classifies severity
and posts processed alerts to Flask backend via HTTP.
Note: Run this where PySpark is available & with JAVA_HOME set.
"""
import json
import requests
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, LongType

from config import KAFKA_BOOTSTRAP, KAFKA_TOPIC

FLASK_ENDPOINT = "http://localhost:5000/ingest"  # endpoint to post processed alerts

def main():
    spark = SparkSession.builder         .appName("DisasterProcessor")         .master("local[*]")         .getOrCreate()

    schema = StructType([
        StructField("id", LongType(), True),
        StructField("type", StringType(), True),
        StructField("magnitude", DoubleType(), True),
        StructField("text", StringType(), True),
        StructField("timestamp", StringType(), True),
        StructField("location", StructType([
            StructField("lat", DoubleType(), True),
            StructField("lon", DoubleType(), True),
            StructField("city", StringType(), True)
        ]), True)
    ])

    df = spark.readStream         .format("kafka")         .option("kafka.bootstrap.servers", KAFKA_BOOTSTRAP)         .option("subscribe", KAFKA_TOPIC)         .option("startingOffsets", "latest")         .load()

    value_df = df.selectExpr("CAST(value AS STRING) as json_str")
    parsed = value_df.select(from_json(col("json_str"), schema).alias("data")).select("data.*")

    def foreach_batch_function(batch_df, batch_id):
        records = batch_df.toPandas().to_dict(orient="records")
        for r in records:
            r2 = {
                "alert_id": str(r.get("id")),
                "type": r.get("type"),
                "magnitude": r.get("magnitude"),
                "text": r.get("text"),
                "timestamp": r.get("timestamp"),
                "lat": r.get("location", {}).get("lat") if r.get("location") else None,
                "lon": r.get("location", {}).get("lon") if r.get("location") else None,
                "city": r.get("location", {}).get("city") if r.get("location") else None
            }
            try:
                requests.post(FLASK_ENDPOINT, json=r2, timeout=3)
            except Exception as e:
                print("POST failed:", e)

    query = parsed.writeStream.foreachBatch(foreach_batch_function).start()
    query.awaitTermination()

if __name__ == "__main__":
    main()
