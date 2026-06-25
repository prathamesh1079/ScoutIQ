from app.database.db import db

from app.models.player import Player
from app.models.team import Team

from app.services.api_football import APIFootballClient


class PlayersIngestor:

    def __init__(self):
        self.api = APIFootballClient()

    def ingest(self):

        teams = Team.query.all()

        players_loaded = 0

        for team in teams:

            print(
                f"\nLoading Players: "
                f"{team.name}"
            )

            try:

                data = self.api.get(
                    "players",
                    {
                        "team": team.api_id,
                        "season": 2024
                    }
                )

            except Exception as e:

                print(
                    f"Failed Team "
                    f"{team.name}: {e}"
                )

                continue

            for item in data.get(
                "response",
                []
            ):

                player_data = item.get(
                    "player",
                    {}
                )

                api_id = player_data.get(
                    "id"
                )

                existing = Player.query.filter_by(
                    api_id=api_id
                ).first()

                if existing:
                    continue

                birth = player_data.get(
                    "birth",
                    {}
                )

                player = Player(

                    api_id=api_id,

                    firstname=player_data.get(
                        "firstname"
                    ),

                    lastname=player_data.get(
                        "lastname"
                    ),

                    age=player_data.get(
                        "age"
                    ),

                    birth_date=birth.get(
                        "date"
                    ),

                    birth_place=birth.get(
                        "place"
                    ),

                    birth_country=birth.get(
                        "country"
                    ),

                    nationality=player_data.get(
                        "nationality"
                    ),

                    height=player_data.get(
                        "height"
                    ),

                    weight=player_data.get(
                        "weight"
                    ),

                    injured=player_data.get(
                        "injured",
                        False
                    ),

                    photo=player_data.get(
                        "photo"
                    )
                )

                db.session.add(
                    player
                )

                players_loaded += 1

            db.session.commit()

            print(
                f"Players Loaded: "
                f"{players_loaded}"
            )

        return {
            "players_loaded":
            players_loaded
        }