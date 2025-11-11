"""CLI команда для генерации отчетов."""
import asyncio

import click

from ...core.prompt_loader import load_prompt_objects
from ...core.test_loader import load_testcase_objects
from ...core.test_executor import TestExecutor
from ...core.report_generator import ReportGenerator


@click.command(name="report", help="Запустить тесты и сформировать отчеты")
def report_cmd() -> None:  # pragma: no cover - оболочка CLI
    prompts = load_prompt_objects()
    tests = load_testcase_objects()
    executor = TestExecutor()
    reporter = ReportGenerator()

    async def _run() -> None:
        results = await executor.run_tests(prompts, tests)
        reporter.to_markdown(results, "report.md")
        reporter.to_json(results, "report.json")
        click.echo("Сформированы отчеты: report.md, report.json")

    asyncio.run(_run())
