"""Анализ промптов для поиска возможностей оптимизации."""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

from ..models.prompt import Prompt
from ..models.optimization import OptimizationSuggestion


@dataclass
class PromptIssue:
    """Описание найденной потенциальной проблемы промпта."""

    description: str


class PromptAnalyzer:
    """Простейший анализатор промптов (MVP).

    Проверяет длину, наличие примеров и базовые параметры модели.
    """

    def analyze(self, prompt: Prompt) -> List[OptimizationSuggestion]:
        suggestions: List[OptimizationSuggestion] = []

        # Если промпт слишком длинный
        if len(prompt.content.split()) > 500:
            suggestions.append(
                OptimizationSuggestion(
                    id=f"opt-len-{prompt.id}",
                    prompt_id=prompt.id,
                    suggestion_type="refactoring",
                    description="Промпт слишком длинный, рекомендуется сократить",
                    current_value=len(prompt.content.split()),
                    suggested_value=300,
                    expected_improvement=0.1,
                    confidence=0.7,
                    rationale="Короткие промпты часто дешевле и понятнее",
                )
            )

        # Если не используются few-shot примеры (очень грубая эвристика)
        if "Пример:" not in prompt.content and "Example:" not in prompt.content:
            suggestions.append(
                OptimizationSuggestion(
                    id=f"opt-fs-{prompt.id}",
                    prompt_id=prompt.id,
                    suggestion_type="few_shot",
                    description="Добавить 1-3 примера (few-shot) для повышения стабильности",
                    current_value=0,
                    suggested_value=3,
                    expected_improvement=0.15,
                    confidence=0.8,
                    rationale="Few-shot примеры улучшают качество ответов",
                )
            )

        return suggestions
