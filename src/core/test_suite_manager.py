"""Управление наборами тестов (TestSuite).

MVP: работа на основе именованных списков тест-кейсов.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

from ..models.test_case import TestCase


@dataclass
class TestSuite:
    """Простой набор тестов."""

    id: str
    name: str
    test_case_ids: List[str] = field(default_factory=list)


class TestSuiteManager:
    """Управляет наборами тестов в памяти.

    В дальнейшем можно заменить на хранение в файлах или БД.
    """

    def __init__(self) -> None:
        self.suites: Dict[str, TestSuite] = {}

    def create_suite(self, suite_id: str, name: str, test_case_ids: List[str]) -> None:
        self.suites[suite_id] = TestSuite(id=suite_id, name=name, test_case_ids=test_case_ids)

    def get_tests_for_suite(self, suite_id: str, tests: List[TestCase]) -> List[TestCase]:
        suite = self.suites.get(suite_id)
        if not suite:
            return tests
        ids = set(suite.test_case_ids)
        return [t for t in tests if t.id in ids]
