"""Инициализация SQLite-базы данных для хранения результатов.
"""
import sqlite3
from pathlib import Path

from ..utils.config import settings


def get_connection() -> sqlite3.Connection:
    """Получить соединение с базой данных.

    При необходимости создаёт файл базы данных и таблицы.
    """

    db_path = Path(settings.db_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    _init_schema(conn)
    return conn


def _init_schema(conn: sqlite3.Connection) -> None:
    """Создать таблицы, если они отсутствуют."""

    cur = conn.cursor()
    # Таблица результатов тестов
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS test_results (
            id TEXT PRIMARY KEY,
            prompt_id TEXT NOT NULL,
            test_case_id TEXT NOT NULL,
            status TEXT NOT NULL,
            actual_output TEXT,
            metrics_json TEXT,
            execution_time REAL,
            cost REAL,
            error_message TEXT,
            executed_at TEXT,
            model_version TEXT,
            cache_hit INTEGER
        )
        """
    )
    conn.commit()
