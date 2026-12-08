# CIS-117 Final Project - Numerical Integration Lab
# Local SQLite storage for experiments and quiz attempts.

import json
import sqlite3
from contextlib import closing
from pathlib import Path

DATABASE_PATH = Path(__file__).resolve().parent / "experiments.sqlite3"


def connect():
    """Open a database connection with a three-second busy timeout."""
    return sqlite3.connect(DATABASE_PATH, timeout=3.0)


def initialize_database():
    """Create the local tables if they do not exist."""
    with closing(connect()) as connection, connection:
        connection.execute("""CREATE TABLE IF NOT EXISTS experiments (
            id INTEGER PRIMARY KEY, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            payload TEXT NOT NULL)""")
        connection.execute("""CREATE TABLE IF NOT EXISTS quiz_attempts (
            id INTEGER PRIMARY KEY, created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            topic TEXT NOT NULL, difficulty TEXT NOT NULL,
            questions TEXT NOT NULL, answers TEXT NOT NULL, score INTEGER NOT NULL)""")


def save_experiment(experiment):
    """Save an experiment and return its row id."""
    initialize_database()
    with closing(connect()) as connection, connection:
        return connection.execute("INSERT INTO experiments(payload) VALUES (?)",
                                  (json.dumps(experiment, allow_nan=False),)).lastrowid


def load_experiments():
    """Return experiments newest first."""
    initialize_database()
    with closing(connect()) as connection:
        records = []
        rows = connection.execute(
            "SELECT id, created_at, payload FROM experiments ORDER BY id DESC")
        for row_id, created, payload in rows:
            record = json.loads(payload)
            record["id"] = row_id
            record["created_at"] = created
            records.append(record)
        return records


def save_quiz_attempt(topic, difficulty, questions, answers, score):
    """Save questions, selected answers and score as one completed attempt."""
    initialize_database()
    with closing(connect()) as connection, connection:
        return connection.execute(
            "INSERT INTO quiz_attempts(topic,difficulty,questions,answers,score) VALUES (?,?,?,?,?)",
            (topic, difficulty, json.dumps(questions, allow_nan=False), json.dumps(answers, allow_nan=False), score)).lastrowid


def load_quiz_attempts():
    """Return completed quiz attempts newest first, with decoded answers."""
    initialize_database()
    with closing(connect()) as connection:
        return [{"id": row[0], "created_at": row[1], "topic": row[2],
                 "difficulty": row[3], "questions": json.loads(row[4]),
                 "answers": json.loads(row[5]), "score": row[6]}
                for row in connection.execute(
                    "SELECT id,created_at,topic,difficulty,questions,answers,score "
                    "FROM quiz_attempts ORDER BY id DESC")]
