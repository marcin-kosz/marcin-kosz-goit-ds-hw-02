import sqlite3
import random
from faker import Faker
from pathlib import Path

fake = Faker()

DB_PATH = Path("database/tasks.db")

conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON;")
cursor = conn.cursor()

statuses = ['new', 'in progress', 'completed']

cursor.executemany(
    "INSERT OR IGNORE INTO status (name) VALUES (?)",
    [(s,) for s in statuses]
)
users = []

for _ in range(15):
    users.append((fake.name(), fake.unique.email()))

cursor.executemany(
    "INSERT INTO users (fullname, email) VALUES (?, ?)",
    users
)

cursor.execute("SELECT id FROM users")
user_ids = [row[0] for row in cursor.fetchall()]

cursor.execute("SELECT id FROM status")
status_ids = [row[0] for row in cursor.fetchall()]

tasks = []

for _ in range(50):
    description = fake.text() if random.choice([True, False]) else None

    tasks.append((
        fake.sentence(nb_words=5),
        description,
        random.choice(status_ids),
        random.choice(user_ids)
    ))

cursor.executemany("""
INSERT INTO tasks (title, description, status_id, user_id)
VALUES (?, ?, ?, ?)
""", tasks)

conn.commit()
conn.close()

print("Database seeded successfully.")