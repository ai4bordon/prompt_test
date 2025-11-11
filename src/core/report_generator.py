"""Генерация отчетов по результатам тестов.
"""
from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Iterable, List

from ..models.test_result import TestResult


class ReportGenerator:
    """Создание Markdown и JSON отчетов."""

    def __init__(self, out_dir: str = "data/reports") -> None:
        self.out_path = Path(out_dir)
        self.out_path.mkdir(parents=True, exist_ok=True)

    def to_markdown(self, results: Iterable[TestResult], filename: str) -> Path:
        path = self.out_path / filename
        lines: List[str] = ["# Отчет по качеству промптов", ""]
        grouped = defaultdict(list)
        for r in results:
            grouped[r.prompt_id].append(r)
        for prompt_id, items in grouped.items():
            lines.append(f"## Промпт {prompt_id}")
            for r in items:
                m = r.metrics
                lines.append(
                    f"- Тест {r.test_case_id}: статус={r.status}, "
                    f"accuracy={m.accuracy}, rel={m.relevance}, coh={m.coherence}, "
                    f"sim={m.semantic_similarity}, cost={m.cost}, time={m.execution_time}, "
                    f"overall={m.overall_score}"
                )
            lines.append("")
        path.write_text("\n".join(lines), encoding="utf-8")
        return path

    def to_json(self, results: Iterable[TestResult], filename: str) -> Path:
        path = self.out_path / filename
        data = []
        for r in results:
            data.append(
                {
                    "id": r.id,
                    "prompt_id": r.prompt_id,
                    "test_case_id": r.test_case_id,
                    "status": r.status,
                    "metrics": r.metrics.__dict__,
                }
            )
        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return path
