import json
import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path("safescope.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize():

    conn = get_connection()

    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS moderation_logs (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            text TEXT NOT NULL,

            top_category TEXT,

            risk_score REAL,

            decision TEXT,

            scores TEXT,

            created_at TEXT

        )
        """
    )

    conn.commit()
    conn.close()


def save(text, result):

    conn = get_connection()

    conn.execute(
        """
        INSERT INTO moderation_logs
        (
            text,
            top_category,
            risk_score,
            decision,
            scores,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            text,
            result["top_category"],
            result["risk_score"],
            result["decision"],
            json.dumps(result["scores"]),
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ),
    )

    conn.commit()
    conn.close()


def fetch_recent(limit=20):

    conn = get_connection()

    rows = conn.execute(
        """
        SELECT
            text,
            top_category,
            risk_score,
            decision,
            created_at

        FROM moderation_logs

        ORDER BY id DESC

        LIMIT ?
        """,
        (limit,),
    ).fetchall()

    conn.close()

    return rows


def category_distribution():

    conn = get_connection()

    rows = conn.execute(
        """
        SELECT
            top_category,
            COUNT(*)

        FROM moderation_logs

        GROUP BY top_category

        ORDER BY COUNT(*) DESC
        """
    ).fetchall()

    conn.close()

    return rows


def decision_distribution():

    conn = get_connection()

    rows = conn.execute(
        """
        SELECT
            decision,
            COUNT(*)

        FROM moderation_logs

        GROUP BY decision
        """
    ).fetchall()

    conn.close()

    return rows