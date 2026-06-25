from app.database.db import db

from app.models.country import Country
from app.models.competition import Competition
from app.models.season import Season

from app.services.api_football import APIFootballClient


class CompetitionsIngestor:

    def __init__(self):
        self.api = APIFootballClient()

    def ingest(self):

        data = self.api.get("leagues")

        competitions_loaded = 0
        seasons_loaded = 0

        for item in data.get("response", []):

            league = item.get("league", {})
            country_data = item.get("country", {})
            seasons = item.get("seasons", [])

            country = None

            country_name = country_data.get("name")

            if country_name:

                country = Country.query.filter_by(
                    name=country_name
                ).first()

                if not country:

                    country = Country(
                        name=country_name,
                        code=country_data.get("code"),
                        flag=country_data.get("flag")
                    )

                    db.session.add(country)
                    db.session.flush()

            competition = Competition.query.filter_by(
                api_id=league.get("id")
            ).first()

            if not competition:

                competition = Competition(
                    api_id=league.get("id"),
                    country_id=country.id if country else None,
                    name=league.get("name"),
                    type=league.get("type"),
                    logo=league.get("logo")
                )

                db.session.add(competition)

                db.session.flush()

                competitions_loaded += 1

            for season_data in seasons:

                year = season_data.get("year")

                existing = Season.query.filter_by(
                    competition_id=competition.id,
                    year=year
                ).first()

                if existing:
                    continue

                season = Season(
                    competition_id=competition.id,
                    year=year,
                    start_date=season_data.get("start"),
                    end_date=season_data.get("end"),
                    current=season_data.get("current", False)
                )

                db.session.add(season)

                seasons_loaded += 1

        db.session.commit()

        return {
            "competitions_loaded": competitions_loaded,
            "seasons_loaded": seasons_loaded
        }