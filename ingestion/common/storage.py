import json
import os
from datetime import datetime

from azure.identity import DefaultAzureCredential
from azure.storage.filedatalake import DataLakeServiceClient


def save_json(data, folder, bronze_path, config=None):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    date_partition = datetime.now().strftime("%Y-%m-%d")
    file_name = f"{timestamp}.json"

    # Azure ADLS Gen2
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

        file_system_client = service_client.get_file_system_client(
            container_name
        )

        directory_path = (
            f"{folder}/date={date_partition}"
        )

        directory_client = file_system_client.get_directory_client(
            directory_path
        )

        # Create directory if it does not exist
        try:
            directory_client.create_directory()
        except Exception:
            pass

        file_client = directory_client.get_file_client(
            file_name
        )

        json_data = json.dumps(
            data,
            indent=4
        )

        # Explicitly create the file
        file_client.create_file()

        # Upload JSON
        file_client.append_data(
            data=json_data,
            offset=0,
            length=len(json_data)
        )

        # Finalize the file
        file_client.flush_data(
            offset=len(json_data)
        )

        return (
            f"abfss://{container_name}@"
            f"{account_name}.dfs.core.windows.net/"
            f"{directory_path}/{file_name}"
        )

    # Local storage fallback
    local_path = (
        f"{bronze_path}/{folder}/"
        f"date={date_partition}/"
        f"{file_name}"
    )

    os.makedirs(
        os.path.dirname(local_path),
        exist_ok=True
    )

    with open(local_path, "w") as file:
        json.dump(
            data,
            file,
            indent=4
        )

    return local_path