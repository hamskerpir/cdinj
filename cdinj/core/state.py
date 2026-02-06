import sqlite3

from cdinj.core.config import settings


class StateManager:
    """Manages the application state using SQLite."""

    def __init__(self):
        self.db_path = settings.config_dir / "state.db"
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS repositories (
                    path TEXT PRIMARY KEY,
                    last_indexed_sha TEXT,
                    indexed_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def update_repo(self, path: str, sha: str):
        with sqlite3.connect(self.db_path) as conn:
            query = (
                "INSERT OR REPLACE INTO repositories (path, last_indexed_sha, indexed_at) "
                "VALUES (?, ?, CURRENT_TIMESTAMP)"
            )
            conn.execute(query, (path, sha))

    def get_repos(self) -> list[tuple[str, str]]:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute("SELECT path, last_indexed_sha FROM repositories")
            return cursor.fetchall()

    def get_repo_sha(self, path: str) -> str | None:
        with sqlite3.connect(self.db_path) as conn:
            query = "SELECT last_indexed_sha FROM repositories WHERE path = ?"
            cursor = conn.execute(query, (path,))
            row = cursor.fetchone()
            return row[0] if row else None
