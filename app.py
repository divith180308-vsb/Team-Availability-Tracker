from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "team-availability-secret"

DATABASE = Path(__file__).resolve().parent / "team.db"

VALID_STATUSES = ["Available", "Busy", "Away"]


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Available',
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    count = connection.execute(
        "SELECT COUNT(*) FROM members"
    ).fetchone()[0]

    if count == 0:
        sample_members = [
            ("Alex", "Developer", "Available"),
            ("Priya", "Designer", "Busy"),
            ("Sam", "Project Manager", "Away")
        ]

        connection.executemany("""
            INSERT INTO members (name, role, status)
            VALUES (?, ?, ?)
        """, sample_members)

    connection.commit()
    connection.close()


@app.route("/")
def home():
    connection = get_connection()

    members = connection.execute("""
        SELECT id, name, role, status, updated_at
        FROM members
        ORDER BY name
    """).fetchall()

    connection.close()
    return render_template(
        "index.html",
        members=members,
        statuses=VALID_STATUSES
    )


@app.route("/add-member", methods=["POST"])
def add_member():
    name = request.form.get("name", "").strip()
    role = request.form.get("role", "").strip()

    if not name or not role:
        flash("Please enter both name and role.")
        return redirect(url_for("home"))

    connection = get_connection()
    connection.execute("""
        INSERT INTO members (name, role, status)
        VALUES (?, ?, 'Available')
    """, (name, role))

    connection.commit()
    connection.close()

    flash("Team member added.")
    return redirect(url_for("home"))


@app.route("/update-status/<int:member_id>", methods=["POST"])
def update_status(member_id):
    status = request.form.get("status", "")

    if status not in VALID_STATUSES:
        flash("Please choose a valid availability status.")
        return redirect(url_for("home"))

    connection = get_connection()

    connection.execute("""
        UPDATE members
        SET status = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    """, (status, member_id))

    connection.commit()
    connection.close()

    flash("Availability status updated.")
    return redirect(url_for("home"))


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)