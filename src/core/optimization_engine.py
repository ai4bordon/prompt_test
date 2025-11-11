"""Движок применения предложений по оптимизации."""
from __future__ import annotations

from typing import List

from ..models.optimization import OptimizationSuggestion
from ..models.prompt import Prompt


class OptimizationEngine:
    """Применяет предложения OptimizationSuggestion к промптам.

    MVP: возвращает новые версии промптов без изменения исходных файлов.
    """

    def apply(self, prompt: Prompt, suggestions: List[OptimizationSuggestion]) -> Prompt:
        content = prompt.content

        for s in suggestions:
            if s.suggestion_type == "refactoring":
                # Упрощенная заглушка: не меняем текст, только фиксируем факт применения.
                continue
            if s.suggestion_type == "few_shot":
                if "Пример:" not in content and "Example:" not in content:
                    content += "\n\nПример: <вставьте пример использования>"

        return Prompt(
            id=prompt.id,
            name=prompt.name,
            content=content,
            model=prompt.model,
            temperature=prompt.temperature,
            max_tokens=prompt.max_tokens,
            top_p=prompt.top_p,
            version=prompt.version,
            tags=prompt.tags,
            metadata=prompt.metadata,
            created_at=prompt.created_at,
            updated_at=prompt.updated_at,
            created_by=prompt.created_by,
        )
