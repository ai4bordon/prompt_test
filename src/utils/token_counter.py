"""Подсчет токенов для оценки стоимости.

Для простоты здесь используется длина текста как приближение.
При интеграции с конкретными моделями можно заменить на tiktoken и аналоги.
"""
from typing import Tuple


def estimate_tokens(text: str) -> int:
    """Грубая оценка количества токенов по числу слов.

    Это упрощенный подход, достаточный для первых итераций.
    """

    return max(1, len(text.split()))


def estimate_cost(token_count: int, price_per_1k: float) -> float:
    """Оценить стоимость по числу токенов и цене за 1000 токенов."""

    return (token_count / 1000.0) * price_per_1k
