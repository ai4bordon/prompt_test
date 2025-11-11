"""Провайдер для работы с Anthropic Claude."""
import os
from typing import Any, Dict

from anthropic import Anthropic  # type: ignore

from .base_provider import BaseAIProvider


class AnthropicProvider(BaseAIProvider):
    """Реализация провайдера для Anthropic Claude."""

    def __init__(self, model: str = "claude-3-opus-20240229") -> None:
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise RuntimeError("ANTHROPIC_API_KEY не задан")
        self.client = Anthropic(api_key=api_key)
        self.model = model

    async def generate(self, prompt: str, **kwargs: Any) -> Dict[str, Any]:
        # Аналогично OpenAI, для полноценных async-вызовов потребуется aiohttp/httpx.
        response = self.client.messages.create(
            model=self.model,
            max_tokens=kwargs.get("max_tokens", 512),
            messages=[{"role": "user", "content": prompt}],
        )
        content = response.content[0].text if response.content else ""
        # Антропик может не отдавать usage в явном виде — оставляем структуру для совместимости.
        return {
            "output": content,
            "usage": {},
            "model": self.model,
        }
