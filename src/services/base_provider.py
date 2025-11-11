"""Базовый интерфейс для провайдеров ИИ.
Все комментарии на русском языке.
"""
from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseAIProvider(ABC):
    """Абстрактный провайдер для вызова моделей ИИ."""

    @abstractmethod
    async def generate(self, prompt: str, **kwargs: Any) -> Dict[str, Any]:
        """Выполнить запрос к модели ИИ и вернуть сырой ответ.

        Должен возвращать словарь с полями:
        - output: str — текст ответа
        - usage: dict — информация об использовании токенов
        - model: str — имя используемой модели
        """
        raise NotImplementedError
