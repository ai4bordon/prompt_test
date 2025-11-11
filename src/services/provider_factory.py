"""Фабрика провайдеров ИИ."""
from typing import Literal

from .anthropic_provider import AnthropicProvider
from .base_provider import BaseAIProvider
from .openai_provider import OpenAIProvider


ProviderName = Literal["openai", "anthropic"]


def get_provider(name: ProviderName, model: str | None = None) -> BaseAIProvider:
    """Создать провайдер по имени.

    :param name: Имя провайдера ("openai" или "anthropic").
    :param model: Необязательное имя модели.
    """

    if name == "openai":
        return OpenAIProvider(model=model or "gpt-4")
    if name == "anthropic":
        return AnthropicProvider(model=model or "claude-3-opus-20240229")
    raise ValueError(f"Неизвестный провайдер: {name}")
