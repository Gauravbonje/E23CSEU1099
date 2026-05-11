import requests

from logging_middleware.logger import Log
from logging_middleware.config import (
    BASE_URL,
    ACCESS_TOKEN
)


headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}


def fetch_depots():

    url = f"{BASE_URL}/depots"

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=3
        )

        response.raise_for_status()

        Log(
            "backend",
            "info",
            "api",
            "Fetched depots successfully"
        )

        return response.json()

    except Exception as e:

        Log(
            "backend",
            "error",
            "api",
            f"Depot fetch failed: {str(e)}"
        )

        return {
            "depots": []
        }


def fetch_vehicles():

    url = f"{BASE_URL}/vehicles"

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=3
        )

        response.raise_for_status()

        Log(
            "backend",
            "info",
            "api",
            "Fetched vehicles successfully"
        )

        return response.json()

    except Exception as e:

        Log(
            "backend",
            "error",
            "api",
            f"Vehicle fetch failed: {str(e)}"
        )

        return {
            "vehicles": []
        }