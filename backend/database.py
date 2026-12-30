import os
import sqlite3
from typing import Any, Dict, List

DB_PATH = os.environ.get("DOOMSDAY_DB_PATH", "doomsday.db")


class Database:
    """SQLite persistence layer structured for clean migration to PostgreSQL."""

    def __init__(self, path: str = DB_PATH) -> None:
        self.path = path
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS alerts (
                    id TEXT PRIMARY KEY,
                    category TEXT NOT NULL,
                    severity TEXT NOT NULL,
                    source_id TEXT NOT NULL,
                    dest_id TEXT NOT NULL,
                    timestamp TEXT NOT NULL,
                    evidence TEXT NOT NULL,
                    engine TEXT NOT NULL,
                    confidence INTEGER NOT NULL,
                    recommended_action TEXT NOT NULL,
                    status TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS audit_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    category TEXT NOT NULL,
                    node_id TEXT NOT NULL,
                    title TEXT NOT NULL,
                    detail TEXT NOT NULL
                );
                """
            )

    def save_alert(self, alert: Dict[str, Any]) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT OR REPLACE INTO alerts
                (id, category, severity, source_id, dest_id, timestamp, evidence, engine, confidence, recommended_action, status)
                VALUES (:id, :category, :severity, :source_id, :dest_id, :timestamp, :evidence, :engine, :confidence, :recommended_action, :status)
                """,
                alert,
            )

    def log_event(self, timestamp: str, category: str, node_id: str, title: str, detail: str) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO audit_logs (timestamp, category, node_id, title, detail)
                VALUES (?, ?, ?, ?, ?)
                """,
                (timestamp, category, node_id, title, detail),
            )

    def get_recent_logs(self, limit: int = 80) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT timestamp, category, node_id, title, detail FROM audit_logs ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]

    def clear_all(self) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM alerts")
            conn.execute("DELETE FROM audit_logs")
