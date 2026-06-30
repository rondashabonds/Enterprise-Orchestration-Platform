import json
import sqlite3
import os
import logging

INPUT_FILE = "reports/users.json"
DB_FILE = "database/users.db"

os.makedirs("database", exist_ok=True)
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/application.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def load_users_to_database():
    logging.info("Starting database load process.")

    with open(INPUT_FILE, "r") as file:
        data = json.load(file)

    users = data["users"]

    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            first_name TEXT,
            last_name TEXT,
            email TEXT,
            phone TEXT,
            company TEXT
        )
    """)

    for user in users:
        cursor.execute("""
            INSERT OR REPLACE INTO users
            (id, first_name, last_name, email, phone, company)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            user.get("id"),
            user.get("firstName"),
            user.get("lastName"),
            user.get("email"),
            user.get("phone"),
            user.get("company", {}).get("name")
        ))

    conn.commit()
    conn.close()

    logging.info(f"Database load complete. Loaded {len(users)} users.")
    print("Database load complete.")
    print(f"Loaded {len(users)} users into {DB_FILE}")

if __name__ == "__main__":
    load_users_to_database()