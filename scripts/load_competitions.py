from app import create_app

from app.ingestion.competitions_ingestor import (
    CompetitionsIngestor
)

app = create_app()

with app.app_context():

    ingestor = CompetitionsIngestor()

    result = ingestor.ingest()

    print("\n=== LOAD COMPLETE ===\n")

    print(
        f"Competitions Loaded: "
        f"{result['competitions_loaded']}"
    )

    print(
        f"Seasons Loaded: "
        f"{result['seasons_loaded']}"
    )