import sqlite3

conn = sqlite3.connect("instance/scoutiq.db")
cursor = conn.cursor()

# List all tables
tables = cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table';"
).fetchall()

for (table,) in tables:
    print(f"\n===== {table} =====")
    cursor.execute(f"PRAGMA table_info({table})")
    for col in cursor.fetchall():
        print(col)

conn.close()