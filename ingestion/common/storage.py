import json
import os
from datetime import datetime

from azure.identity import DefaultAzureCredential
from azure.storage.filedatalake import DataLakeServiceClient


def save_json(data, folder, bronze_path, config=None):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    date_partition = datetime.now().strftime("%Y-%m-%d")

    # -----------------------------------------
    # Azure ADLS Gen2
    # -----------------------------------------
    if config and config["storage"].get("backend") == "azure":

        account_name = config["storage"]["account_name"]
        container_name = config["storage"]["container_name"]

        account_url = (
            f"https://{account_name}.dfs.core.windows.net"
        )

        credential = DefaultAzureCredential()

        service_client = DataLakeServiceClient(
            account_url=account_url,
            credential=credential
        )

        file_system_client = (
            service_client.get_file_system_client(
                file_system=container_name
            )
        )

        # -----------------------------------------
        # Bronze partition
        # -----------------------------------------

        directory_path = (
            f"{folder}/"
            f"date={date_partition}"
        )

        # Create directory
        directory_client = (
            file_system_client.get_directory_client(
                directory_path
            )
        )

        try:
            directory_client.create_directory()
        except Exception as e:
            # Directory may already exist
            if "PathAlreadyExists" not in str(e):
                raise

        # -----------------------------------------
        # Create file
        # -----------------------------------------

        file_name = f"{timestamp}.json"

        file_client = (
            directory_client.create_file(
                file_name
            )
        )

        # -----------------------------------------
        # Upload raw JSON
        # -----------------------------------------

        json_data = json.dumps(
            data,
            indent=4
        )

        file_client.append_data(
            data=json_data,
            offset=0,
            length=len(json_data)
        )

        file_client.flush_data(
            len(json_data)
        )

        return (
            f"abfss://{container_name}@"
            f"{account_name}.dfs.core.windows.net/"
            f"{directory_path}/{file_name}"
        )

    # -----------------------------------------
    # Local filesystem
    # -----------------------------------------

    timestamp_path = (
        f"{bronze_path}/{folder}/"
        f"date={date_partition}/"
        f"{timestamp}.json"
    )

    os.makedirs(
        os.path.dirname(timestamp_path),
        exist_ok=True
    )

    with open(
        timestamp_path,
        "w"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )

    return timestamp_path