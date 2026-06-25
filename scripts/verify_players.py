from app import create_app

from app.models.player import Player

app = create_app()

with app.app_context():

    print(
        "\n=== PLAYER COUNT ===\n"
    )

    print(
        "Players:",
        Player.query.count()
    )

    print(
        "\nSample Players:\n"
    )

    players = (
        Player.query
        .limit(10)
        .all()
    )

    for player in players:

        print(
            player.id,
            player.firstname,
            player.lastname
        )