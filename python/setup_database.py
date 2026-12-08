"""
Creates the weather_analyzer database by running database/schema.sql.
Run once:  python setup_database.py
"""
import os
import mysql.connector

from db_config import DB_CONFIG

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = os.path.join(HERE, "..", "database", "schema.sql")

# Connect WITHOUT choosing a database, because schema.sql creates it
config = {k: v for k, v in DB_CONFIG.items() if k != "database"}
conn = mysql.connector.connect(**config)
cursor = conn.cursor()

# Remove comment lines, then split the file into single statements
with open(SCHEMA, encoding="utf-8") as f:
    lines = [ln for ln in f if not ln.strip().startswith("--")]
statements = [s.strip() for s in "".join(lines).split(";") if s.strip()]

for stmt in statements:
    cursor.execute(stmt)
    if cursor.with_rows:          # a SELECT query: print its result
        print("\n" + stmt.splitlines()[0][:70] + " ...")
        print([d[0] for d in cursor.description])
        for row in cursor.fetchall():
            print(row)

conn.commit()
cursor.close()
conn.close()
print(f"\nDone: ran {len(statements)} statements. Database 'weather_analyzer' is ready.")
