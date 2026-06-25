from app.database.db import db

from app.models.country import Country
from app.models.team import Team
from app.models.season import Season

from app.services.api_football import APIFootballClient


TOP_LEAGUES = [
    39,     # Premier League
    140,    # La Liga
    135,    # Serie A
    78,     # Bundesliga
    61      # Ligue 1
]


class TeamsIngestor:

    def __init__(self):
        self.api = APIFootballClient()

    def ingest(self):

        seasons = (
            Season.query
            .filter(
                Season.year == 2024
            )
            .all()
        )

        teams_loaded = 0

        for season in seasons:

            league_id = season.competition.api_id

            if league_id not in TOP_LEAGUES:
                continue

            print(
                f"\nLoading League {league_id} "
                f"Season {season.year}"
            )

            try:

                data = self.api.get(
                    "teams",
                    {
                        "league": league_id,
                        "season": season.year
                    }
                )

            except Exception as e:

                print(
                    f"Failed League {league_id}: {e}"
                )

                continue

            for item in data.get("response", []):

                team_data = item.get("team", {})

                api_id = team_data.get("id")

                existing = Team.query.filter_by(
                    api_id=api_id
                ).first()

                if existing:
                    continue

                country_name = team_data.get(
                    "country"
                )

                country = Country.query.filter_by(
                    name=country_name
                ).first()

                team = Team(
                    api_id=api_id,
                    country_id=country.id if country else None,
                    name=team_data.get("name"),
                    code=team_data.get("code"),
                    founded=team_data.get("founded"),
                    national=team_data.get(
                        "national",
                        False
                    ),
                    logo=team_data.get("logo")
                )

                db.session.add(team)

                teams_loaded += 1

            db.session.commit()

            print(
                f"Teams Loaded So Far: "
                f"{teams_loaded}"
            )

        return {
            "teams_loaded": teams_loaded
        }