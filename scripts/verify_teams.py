from app import create_app

from app.models.team import Team

app = create_app()

with app.app_context():

    print("\n=== TEAM COUNT ===\n")

    print(
        "Teams:",
        Team.query.count()
    )

    print("\nSample Teams:\n")

    teams = Team.query.limit(10).all()

    for team in teams:

        print(
            team.id,
            team.name
        )