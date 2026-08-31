import json

from confluent_kafka import Consumer

from ingestion.common.config_loader import load_config
from ingestion.common.storage import save_json


def create_consumer():

    return Consumer(
        {
            "bootstrap.servers": "localhost:9092",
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
                print(message.error())
                continue

            data = json.loads(
                message.value().decode("utf-8")
            )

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