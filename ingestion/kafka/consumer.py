import json
import os

from confluent_kafka import Consumer

from ingestion.common.config_loader import load_config
from ingestion.common.storage import save_json


def create_consumer():

    return Consumer(
        {
            "bootstrap.servers": os.getenv(
                "KAFKA_BOOTSTRAP_SERVERS",
                "localhost:9092"
            ),
            "group.id": "bronze-storage-consumer",
            "auto.offset.reset": "earliest"
        }
    )


def consume_weather():

    config = load_config()

    bronze_path = config["storage"]["bronze_path"]

    consumer = create_consumer()

    consumer.subscribe(["weather"])

    try:

        while True:

            message = consumer.poll(1.0)

            if message is None:
                continue

            if message.error():
                print(f"Kafka error: {message.error()}")
                continue

            # Decode the Kafka message
            raw_data = message.value().decode("utf-8")

            # Print the raw message so we can inspect its structure
            print(f"RAW MESSAGE: {raw_data}")

            # Convert the message from JSON string to Python object
            try:
                data = json.loads(raw_data)

            except json.JSONDecodeError as e:
                print(f"JSON decoding error: {e}")
                print(f"Problematic message: {raw_data}")
                continue

            # Save the valid message to Bronze storage
            location = save_json(
                data,
                "weather",
                bronze_path,
                config
            )

            print(f"Saved {location}")

    finally:

        consumer.close()


if __name__ == "__main__":

    consume_weather()
