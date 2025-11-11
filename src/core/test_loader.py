"""Загрузка тестовых случаев из файлов.
"""
from __future__ import annotations

from typing import List

from ..models.test_case import TestCase
from .storage import load_tests


def load_testcase_objects() -> List[TestCase]:
    """Загрузить тестовые случаи как объекты TestCase."""

    result: List[TestCase] = []
    for raw in load_tests():
        try:
            case = TestCase(**raw)
            result.append(case)
        except TypeError:
            # Неверная структура теста — пропускаем
            continue
    return result
