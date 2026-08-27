import logging
import os



def get_logger(name):

    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        filename="logs/ingestion.log",
        level=logging.INFO,
        format=
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging.getLogger(name)