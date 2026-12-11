
from flask import Flask, render_template_string
from db import get_db_connection

app = Flask(__name__)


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
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="nl">
    <head>
        <meta charset="UTF-8">
        <title>My Journal</title>
    </head>
    <body>
        <h1>Welkom bij My Journal!</h1>
        <p>Mijn eigen applicatie binnen mijn homelab.</p>
    </body>
    </html>
    """)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
