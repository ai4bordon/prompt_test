"""Провайдер для работы с OpenAI API."""
import os
from typing import Any, Dict

import openai  # type: ignore

from .base_provider import BaseAIProvider


class OpenAIProvider(BaseAIProvider):
    """Реализация провайдера для OpenAI."""

    def __init__(self, model: str = "gpt-4") -> None:
        # Для тестов и локальной разработки допускаем отсутствие ключа.
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            openai.api_key = api_key
        # Если ключа нет (например, в тестах), используем заглушку и не делаем сетевые вызовы
        self._has_api_key = bool(api_key)
        self.model = model

    async def generate(self, prompt: str, **kwargs: Any) -> Dict[str, Any]:
        # Внимание: для реального async-вызова нужен aiohttp/httpx + openai.AsyncClient.
        # Для тестов без API-ключа возвращаем детерминированный ответ-заглушку.
        if not self._has_api_key:
            return {"output": prompt, "usage": {}, "model": self.model}

        response = openai.ChatCompletion.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            **kwargs,
        )
        choice = response["choices"][0]["message"]["content"]
        usage = response.get("usage", {})
        return {
            "output": choice,
            "usage": usage,
            "model": self.model,
        }
