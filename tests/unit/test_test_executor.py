"""Тесты для TestExecutor.
Мокаем провайдера, чтобы не дергать реальные API.
"""
from __future__ import annotations

import asyncio
from typing import Any, Dict

from src.core.test_executor import TestExecutor
from src.models.prompt import Prompt
from src.models.test_case import TestCase
import src.services.provider_factory as provider_factory


class DummyProvider:
    async def generate(self, prompt: str, **_: Any) -> Dict[str, Any]:  # pragma: no cover - простая заглушка
        return {"output": "ok", "usage": {}}


def test_test_executor_success(monkeypatch):
    # Подменяем фабрику провайдеров на заглушку
    monkeypatch.setattr(provider_factory, "get_provider", lambda *_args, **_kw: DummyProvider())

    executor = TestExecutor()
    prompts = [Prompt(id="p1", name="t", content="{x}", model="gpt-4")]
    tests = [TestCase(id="t1", name="case", input_data={"x": "data"}, expected_output="ok")]

    async def _run():
        results = await executor.run_tests(prompts, tests)
        assert len(results) == 1
        r = results[0]
        assert r.prompt_id == "p1"
        assert r.test_case_id == "t1"
        assert r.status == "success"
        assert r.metrics.accuracy == 1.0

    asyncio.run(_run())


def test_test_executor_error(monkeypatch):
    class FailingProvider:
        async def generate(self, prompt: str, **_: Any) -> Dict[str, Any]:  # pragma: no cover
            raise RuntimeError("boom")

    monkeypatch.setattr(provider_factory, "get_provider", lambda *_args, **_kw: FailingProvider())

    executor = TestExecutor()
    prompts = [Prompt(id="p1", name="t", content="{x}", model="gpt-4")]
    tests = [TestCase(id="t1", name="case", input_data={"x": "data"}, expected_output="ok")]

    async def _run():
        results = await executor.run_tests(prompts, tests)
        assert len(results) == 1
        r = results[0]
        assert r.status == "error"
        assert r.metrics.execution_time is not None

    asyncio.run(_run())
