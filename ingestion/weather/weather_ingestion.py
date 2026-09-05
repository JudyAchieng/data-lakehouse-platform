from ingestion.common.api_client import get
from ingestion.common.logger import get_logger
from ingestion.common.config_loader import load_config
from ingestion.kafka.producer import create_producer, publish


logger = get_logger(__name__)


def ingest_weather():

    config = load_config()

    latitude = config["weather"]["city"]["latitude"]
    longitude = config["weather"]["city"]["longitude"]

    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,relativehumidity_2m"
    }

    logger.info("Weather ingestion started")

    data = get(url, params)

    producer = create_producer()

    publish(
        producer,
        "weather",
        data
    )

    logger.info("Weather data published to Kafka topic: weather")


if __name__ == "__main__":
    ingest_weather()