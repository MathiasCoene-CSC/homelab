
from flask import Flask, render_template, request, redirect, url_for, flash
from db import get_db_connection
import os

app = Flask(__name__)
app.secret_key = os.environ["JOURNAL_SECRET_KEY"]


def init_db():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS entries (
                    id SERIAL PRIMARY KEY,
                    title VARCHAR(200) NOT NULL,
                    content TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
        conn.commit()


@app.route("/")
def home():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, title, content, created_at
                FROM entries
                ORDER BY created_at DESC;
            """)
            entries = cur.fetchall()

    entries = [
        {
            "id": entry[0],
            "title": entry[1],
            "content": entry[2],
            "created_at": entry[3]
        }
        for entry in entries
    ]

    return render_template("index.html", entries=entries)


@app.route("/entries", methods=["POST"])
def add_entry():
    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()

    if not title or not content:
        flash("Vul zowel een titel als inhoud in.")
        return redirect(url_for("home"))

    if len(title) > 200:
        flash("De titel mag maximaal 200 tekens bevatten.")
        return redirect(url_for("home"))

    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO entries (title, content)
                VALUES (%s, %s);
            """, (title, content))
        conn.commit()

    flash("Je journal-item is opgeslagen!")
    return redirect(url_for("home"))


# Initialize the database when Gunicorn starts
init_db()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
