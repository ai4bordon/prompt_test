"""Модель тестового случая для промпта."""
from dataclasses import dataclass, field
from datetime import datetime, UTC
from typing import Any, Dict, List, Optional


@dataclass
class TestCase:
    """Описание одного тестового случая."""

    id: str
    name: str
    input_data: Dict[str, Any]
    expected_output: Optional[str] = None
    description: Optional[str] = None
    category: str = "happy_path"
    priority: str = "medium"
    tags: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    created_by: Optional[str] = None
