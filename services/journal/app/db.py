
import os
import psycopg


def get_db_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "journal-db"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "journal"),
        user=os.getenv("DB_USER", "journal"),
        password=os.getenv("DB_PASSWORD"),
    )
