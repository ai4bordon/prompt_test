"""Загрузка промптов из файлов.
"""
from __future__ import annotations

from typing import List

from ..models.prompt import Prompt
from .storage import load_prompts


def load_prompt_objects() -> List[Prompt]:
    """Загрузить промпты как объекты Prompt."""

    result: List[Prompt] = []
    for raw in load_prompts():
        try:
            prompt = Prompt(**raw)
            result.append(prompt)
        except TypeError:
            # Неверная структура промпта — пропускаем
            continue
    return result
