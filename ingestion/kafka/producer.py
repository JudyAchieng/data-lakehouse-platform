import json
import os

from confluent_kafka import Producer


def create_producer():

    bootstrap_servers = os.getenv(
        "KAFKA_BOOTSTRAP_SERVERS",
        "localhost:9092"
    )

    return Producer(
        {
            "bootstrap.servers": bootstrap_servers
        }
    )


def publish(producer, topic, data):

    message = json.dumps(data)

    producer.produce(
        topic,
        value=message
    )

    producer.flush()