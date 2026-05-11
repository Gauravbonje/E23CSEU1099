import os

from dotenv import load_dotenv


load_dotenv()


def get_headers():

    return {
        "Authorization": f"Bearer {os.getenv('API_TOKEN')}"
    }