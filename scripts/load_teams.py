from app import create_app

from app.ingestion.teams_ingestor import TeamsIngestor

app = create_app()

with app.app_context():

    ingestor = TeamsIngestor()

    result = ingestor.ingest()

    print("\n=== LOAD COMPLETE ===\n")

    print(
        f"Teams Loaded: "
        f"{result['teams_loaded']}"
    )