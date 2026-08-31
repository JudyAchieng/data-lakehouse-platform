import json

from confluent_kafka import Producer


def create_producer():

    return Producer(
        {
            "bootstrap.servers": "localhost:9092"
        }
    )


def publish(producer, topic, data):

    message = json.dumps(data)

    producer.produce(
        topic,
        value=message
    )

    producer.flush()