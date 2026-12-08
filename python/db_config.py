"""
MySQL connection settings, shared by all the Python scripts.

Do NOT write your password in this file - this file is uploaded to GitHub.
Your password goes in  db_local.py  (copy db_local.example.py to create it).
db_local.py is ignored by Git, so each team member keeps their own password.
"""

try:
    from db_local import DB_PASSWORD
except ImportError:
    raise SystemExit(
        "Missing python/db_local.py\n"
        "Copy python/db_local.example.py to python/db_local.py and put your MySQL password in it."
    )

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": DB_PASSWORD,
    "database": "weather_analyzer",
}
