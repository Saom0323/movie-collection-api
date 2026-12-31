import sqlite3
from contextlib import contextmanager
from pathlib import Path

# movies.db is created in the project folder, next to this file
DB_PATH = Path(__file__).parent / "movies.db"


@contextmanager
def get_db():
    """Open a connection, commit if everything worked, and always close it."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # lets us read columns by name
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def create_table():
    with get_db() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS movies (
                movie_id INTEGER PRIMARY KEY,
                title    TEXT    NOT NULL,
                director TEXT    NOT NULL,
                genre    TEXT    NOT NULL,
                duration INTEGER NOT NULL,
                rating   REAL    NOT NULL
            )
            """
        )
