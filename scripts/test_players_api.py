from app import create_app
from app.services.api_football import APIFootballClient

app = create_app()

with app.app_context():

    api = APIFootballClient()

    data = api.get(
        "players",
        {
            "team": 33,
            "season": 2024
        }
    )

    print("RESULTS:", data["results"])
    print()

    if data["response"]:
        print(data["response"][0])