import sqlite3
from pathlib import Path

DB_PATH = Path("database/tasks.db")
SQL_PATH = Path("sql/create_tables.sql")

DB_PATH.parent.mkdir(exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

with open(SQL_PATH, "r", encoding="utf-8") as file:
    sql_script = file.read()

cursor.executescript(sql_script)

conn.commit()
conn.close()

print("Database and tables created successfully.")