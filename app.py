
from flask import Flask, request, jsonify, send_from_directory
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

DB_NAME = "inventory.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS demo_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT,
            attempts INTEGER,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/<path:filename>")
def files(filename):
    return send_from_directory(".", filename)

@app.route("/submit", methods=["POST"])
def submit():
    data = request.get_json()

    email = data.get("email", "")
    attempts = data.get("attempts", 1)

    conn = sqlite3.connect(DB_NAME)
    conn.execute(
        "INSERT INTO demo_attempts (email, attempts, created_at) VALUES (?, ?, ?)",
        (email, attempts, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
