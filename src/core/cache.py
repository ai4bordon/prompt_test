"""Кэширование результатов тестов.
"""
from __future__ import annotations

import json
from typing import Any, Dict, Optional

from .database import get_connection


class CacheManager:
    """Простой кэш на основе SQLite для результатов тестов."""

    def get(self, result_id: str) -> Optional[Dict[str, Any]]:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "SELECT metrics_json FROM test_results WHERE id = ? AND cache_hit = 1",
            (result_id,),
        )
        row = cur.fetchone()
        if not row:
            return None
        return json.loads(row[0])

    def set(self, result_id: str, metrics: Dict[str, Any]) -> None:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "UPDATE test_results SET metrics_json = ?, cache_hit = 1 WHERE id = ?",
            (json.dumps(metrics, ensure_ascii=False), result_id),
        )
        conn.commit()
