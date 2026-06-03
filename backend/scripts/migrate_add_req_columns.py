"""
Migration: Add added_requirements, deleted_requirements, modified_requirements JSON columns
to the analysis_history table in SQLite.
Run once from the backend directory using the venv python.
"""
import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), "srs_db.sqlite")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Check existing columns
cur.execute("PRAGMA table_info(analysis_history)")
existing = {row[1] for row in cur.fetchall()}
print("Existing columns:", existing)

new_cols = [
    ("added_requirements",   "JSON"),
    ("deleted_requirements", "JSON"),
    ("modified_requirements","JSON"),
]

for col_name, col_type in new_cols:
    if col_name not in existing:
        cur.execute(f"ALTER TABLE analysis_history ADD COLUMN {col_name} {col_type}")
        print(f"  ✅ Added column: {col_name}")
    else:
        print(f"  ℹ️  Column already exists: {col_name}")

conn.commit()
conn.close()
print("\nMigration complete.")
