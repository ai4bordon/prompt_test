"""Модель результата теста промпта."""
from dataclasses import dataclass
from datetime import datetime, UTC
from typing import Optional

from .metrics import Metrics


@dataclass
class TestResult:
    """Результат выполнения одного тестового случая."""

    id: str
    prompt_id: str
    test_case_id: str
    actual_output: str
    metrics: Metrics
    execution_time: float
    cost: float
    status: str
    error_message: Optional[str] = None
    executed_at: datetime = datetime.now(UTC)
    model_version: Optional[str] = None
    cache_hit: bool = False
