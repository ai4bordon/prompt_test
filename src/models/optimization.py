"""Модель предложений по оптимизации промптов."""
from dataclasses import dataclass, field
from datetime import datetime, UTC
from typing import Any, Optional


@dataclass
class OptimizationSuggestion:
    """Предложение по улучшению промпта."""

    id: str
    prompt_id: str
    suggestion_type: str
    description: str
    current_value: Any
    suggested_value: Any
    expected_improvement: float
    confidence: float
    rationale: str
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    applied: bool = False
    applied_at: Optional[datetime] = None
