
from hindsight_client import Hindsight

BANK_ID = "brandpulse-marketing"
BASE_URL = "http://localhost:8888"


def save_memory(content):

    client = Hindsight(base_url=BASE_URL)

    try:

        client.retain(
            bank_id=BANK_ID,
            content=content
        )

    finally:

        client.close()


def get_memory(query):

    client = Hindsight(base_url=BASE_URL)

    try:

        response = client.recall(
            bank_id=BANK_ID,
            query=query
        )

        memories = [
            item.text for item in response.results
        ]

        return "\n".join(memories)

    finally:

        client.close()
