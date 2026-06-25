from app import create_app

from app.ingestion.players_ingestor import (
    PlayersIngestor
)

app = create_app()

with app.app_context():

    ingestor = PlayersIngestor()

    result = ingestor.ingest()

    print(
        "\n=== LOAD COMPLETE ===\n"
    )

    print(
        f"Players Loaded: "
        f"{result['players_loaded']}"
    )