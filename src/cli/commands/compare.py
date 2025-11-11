"""CLI команда для сравнительного анализа промптов."""
import asyncio

import click

from ...core.comparison_engine import ComparisonEngine
from ...core.prompt_loader import load_prompt_objects
from ...core.test_loader import load_testcase_objects
from ...core.test_executor import TestExecutor


@click.command(name="compare", help="Сравнить промпты по метрикам качества")
def compare_cmd() -> None:  # pragma: no cover - оболочка CLI
    prompts = load_prompt_objects()
    tests = load_testcase_objects()
    executor = TestExecutor()
    engine = ComparisonEngine()

    async def _run() -> None:
        results = await executor.run_tests(prompts, tests)
        stats = engine.aggregate(results)
        for s in stats:
            click.echo(
                f"Промпт {s.prompt_id}: тестов={s.count}, "
                f"avg_accuracy={s.avg_accuracy}, avg_cost={s.avg_cost}, "
                f"avg_time={s.avg_execution_time}, avg_rel={s.avg_relevance}, "
                f"avg_overall={s.avg_overall_score}"
            )

    asyncio.run(_run())
