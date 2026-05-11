import requests

from logging_middleware.config import (
    ACCESS_TOKEN,
    LOG_API_URL
)


def Log(stack, level, package, message):

    payload = {
        "stack": stack,
        "level": level,
        "package": package,
        "message": message
    }

    headers = {
        "Authorization": f"Bearer {ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }

    try:

        response = requests.post(
            LOG_API_URL,
            json=payload,
            headers=headers,
            timeout=20
        )

        print("LOG STATUS:", response.status_code)

    except Exception as e:

        print("Logging skipped:", str(e))