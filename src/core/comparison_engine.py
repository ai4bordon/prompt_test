"""Сравнение промптов по результатам тестов."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional

from ..models.test_result import TestResult


@dataclass
class PromptStats:
    """Агрегированные метрики по промпту."""

    prompt_id: str
    count: int
    avg_accuracy: Optional[float]
    avg_cost: Optional[float]
    avg_execution_time: Optional[float]
    avg_relevance: Optional[float]
    avg_overall_score: Optional[float]


class ComparisonEngine:
    """Вычисляет агрегированные метрики и позволяет сравнивать промпты."""

    def aggregate(self, results: Iterable[TestResult]) -> List[PromptStats]:
        by_prompt: Dict[str, List[TestResult]] = defaultdict(list)
        for r in results:
            by_prompt[r.prompt_id].append(r)

        stats: List[PromptStats] = []
        for pid, items in by_prompt.items():
            acc_values = [r.metrics.accuracy for r in items if r.metrics.accuracy is not None]
            cost_values = [r.metrics.cost for r in items if r.metrics.cost is not None]
            time_values = [r.metrics.execution_time for r in items if r.metrics.execution_time is not None]
            rel_values = [r.metrics.relevance for r in items if r.metrics.relevance is not None]
            overall_values = [
                r.metrics.overall_score for r in items if r.metrics.overall_score is not None
            ]

            avg_acc = sum(acc_values) / len(acc_values) if acc_values else None
            avg_cost = sum(cost_values) / len(cost_values) if cost_values else None
            avg_time = sum(time_values) / len(time_values) if time_values else None
            avg_rel = sum(rel_values) / len(rel_values) if rel_values else None
            avg_overall = (
                sum(overall_values) / len(overall_values) if overall_values else None
            )

            stats.append(
                PromptStats(
                    prompt_id=pid,
                    count=len(items),
                    avg_accuracy=avg_acc,
                    avg_cost=avg_cost,
                    avg_execution_time=avg_time,
                    avg_relevance=avg_rel,
                    avg_overall_score=avg_overall,
                )
            )
        return stats
