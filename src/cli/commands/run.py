"""CLI команда для запуска тестов."""
import asyncio

import click

from ...core.prompt_loader import load_prompt_objects
from ...core.test_loader import load_testcase_objects
from ...core.test_executor import TestExecutor


@click.command(name="run", help="Запустить тестирование всех промптов по всем тестам")
def run_cmd() -> None:  # pragma: no cover - оболочка CLI
    prompts = load_prompt_objects()
    tests = load_testcase_objects()
    executor = TestExecutor()

    async def _run() -> None:
        results = await executor.run_tests(prompts, tests)
        click.echo(f"Выполнено результатов: {len(results)}")

    asyncio.run(_run())
