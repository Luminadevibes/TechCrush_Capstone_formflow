
import os
import time

import psycopg
from flask import Flask, jsonify, request
from psycopg.rows import dict_row

app = Flask(__name__)

DATABASE_URL = os.environ.get("DATABASE_URL")


def get_connection():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


def initialize_database():
    for attempt in range(30):
        try:
            with get_connection() as connection:
                connection.execute("""
                    CREATE TABLE IF NOT EXISTS submissions (
                        id SERIAL PRIMARY KEY,
                        name VARCHAR(100) NOT NULL,
                        email VARCHAR(150) NOT NULL,
                        message TEXT NOT NULL,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
            print("Database initialized successfully.")
            return
        except psycopg.OperationalError:
            print(f"Waiting for database... ({attempt + 1}/30)")
            time.sleep(2)

    raise RuntimeError("Could not connect to the database.")


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy"})


@app.route("/api/submissions", methods=["GET"])
def get_submissions():
    with get_connection() as connection:
        records = connection.execute(
            "SELECT * FROM submissions ORDER BY id DESC"
        ).fetchall()

    return jsonify(records)


@app.route("/api/submissions", methods=["POST"])
def create_submission():
    data = request.get_json(silent=True) or {}

    name = str(data.get("name", "")).strip()
    email = str(data.get("email", "")).strip()
    message = str(data.get("message", "")).strip()

    if not name or not email or not message:
        return jsonify({"error": "All fields are required."}), 400

    with get_connection() as connection:
        record = connection.execute(
            """
            INSERT INTO submissions (name, email, message)
            VALUES (%s, %s, %s)
            RETURNING *
            """,
            (name, email, message)
        ).fetchone()

    return jsonify(record), 201


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)
else:
    initialize_database()
