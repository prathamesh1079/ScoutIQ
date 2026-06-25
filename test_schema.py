from app import create_app
from app.database.db import db
from sqlalchemy import inspect

app = create_app()

with app.app_context():
    inspector = inspect(db.engine)

    print("\n=== SCOUTIQ TABLES ===\n")

    for table in inspector.get_table_names():
        print(table)