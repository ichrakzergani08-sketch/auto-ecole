from pathlib import Path
import sqlite3

# Goes up 1 folder from where this script lives to find the main project root
ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "data" / "store.db"
SCHEMA_PATH = ROOT_DIR / "data" / "schema.sql"

# 1. Open the database file
conn = sqlite3.connect(DB_PATH)

# 2. Ask SQLite's secret catalog table for all CREATE TABLE commands
cursor = conn.execute("SELECT sql FROM sqlite_master WHERE sql IS NOT NULL")

# 3. Grab each command (r[0]) and stick a semicolon ';' at the end
statements = [r[0] + ";" for r in cursor]

# 4. Glue them together with new lines and write them into schema.sql
with open(SCHEMA_PATH, "w", encoding="utf-8") as f:
  f.write("\n\n".join(statements))

conn.close()
print(f"Saved {len(statements)} tables to {SCHEMA_PATH}")
