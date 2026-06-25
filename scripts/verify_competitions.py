from app import create_app

from app.models.country import Country
from app.models.competition import Competition
from app.models.season import Season

app = create_app()

with app.app_context():

    print("\n=== DATABASE COUNTS ===\n")

    print("Countries:", Country.query.count())

    print("Competitions:", Competition.query.count())

    print("Seasons:", Season.query.count())