"""Исполнитель тестов промптов.
"""
from __future__ import annotations

import asyncio
import time
import uuid
from typing import Iterable, List

from ..models.metrics import Metrics
from ..models.test_case import TestCase
from ..models.test_result import TestResult
from ..models.prompt import Prompt
from ..utils.logger import logger
from ..utils.token_counter import estimate_cost, estimate_tokens
from .metrics_calculator import MetricsCalculator
from ..services import provider_factory
from ..utils.config import settings


class TestExecutor:
    """Выполняет тесты для набора промптов."""

    def __init__(self) -> None:
        self.metrics_calculator = MetricsCalculator()

    async def run_tests(
        self,
        prompts: Iterable[Prompt],
        test_cases: Iterable[TestCase],
    ) -> List[TestResult]:
        tasks = []
        for prompt in prompts:
            for case in test_cases:
                tasks.append(self._run_single(prompt, case))
        return await asyncio.gather(*tasks)

    async def _run_single(self, prompt: Prompt, case: TestCase) -> TestResult:
        provider = provider_factory.get_provider(getattr(settings, "default_provider", "openai"))

        # Формируем текст промпта из шаблона и входных данных
        filled_prompt = prompt.content.format(**case.input_data)

        start = time.monotonic()
        try:
            response = await provider.generate(filled_prompt)
            output = response["output"]
            elapsed = time.monotonic() - start
            tokens = estimate_tokens(filled_prompt + " " + output)
            cost = estimate_cost(tokens, price_per_1k=0.01)
            metrics: Metrics = self.metrics_calculator.calculate(
                expected=case.expected_output,
                actual=output,
                token_usage=tokens,
                cost=cost,
                execution_time=elapsed,
            )
            status = "success"
            error_message = None
        except Exception as exc:  # noqa: BLE001
            logger.error("Ошибка при выполнении теста: %s", exc)
            output = ""
            elapsed = time.monotonic() - start
            metrics = Metrics(execution_time=elapsed)
            cost = 0.0
            status = "error"
            error_message = str(exc)

        # Успешный или ошибочный результат оформляем единообразно
        return TestResult(
            id=str(uuid.uuid4()),
            prompt_id=prompt.id,
            test_case_id=case.id,
            actual_output=output,
            metrics=metrics,
            execution_time=metrics.execution_time or 0.0,
            cost=metrics.cost or cost,
            status=status,
            error_message=error_message,
        )
