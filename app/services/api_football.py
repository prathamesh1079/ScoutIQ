import time
import requests

from flask import current_app


class APIFootballClient:

    def __init__(self):

        self.base_url = current_app.config[
            "API_FOOTBALL_BASE_URL"
        ]

        self.headers = {
            "x-apisports-key":
            current_app.config[
                "API_FOOTBALL_KEY"
            ]
        }

    def get(self, endpoint, params=None):

        time.sleep(2)

        for attempt in range(5):

            response = requests.get(
                f"{self.base_url}/{endpoint}",
                headers=self.headers,
                params=params,
                timeout=30
            )

            if response.status_code == 429:

                print(
                    f"Rate limit hit. "
                    f"Retry {attempt + 1}/5"
                )

                time.sleep(60)

                continue

            response.raise_for_status()

            return response.json()

        raise Exception(
            "Max retries exceeded"
        )