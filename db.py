import sqlite3
import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "interview_history.db")


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS interviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT,
                question TEXT,
                answer TEXT,
                score INTEGER,
                timestamp TEXT
            )
        """)


def save_interview(topic: str, question: str, answer: str, score: int):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO interviews (topic, question, answer, score, timestamp)
            VALUES (?, ?, ?, ?, ?)
        """, (topic, question, answer, score, timestamp))

    return timestamp


def get_history():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("""
            SELECT id, topic, question, score, timestamp
            FROM interviews
            ORDER BY id DESC
        """)
        rows = cursor.fetchall()

    return [
        {
            "id": r[0],
            "topic": r[1],
            "question": r[2],
            "score": r[3],
            "timestamp": r[4]
        }
        for r in rows
    ]


def get_average_score():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("SELECT AVG(score) FROM interviews")
        avg = cursor.fetchone()[0]

    return round(avg, 2) if avg else 0