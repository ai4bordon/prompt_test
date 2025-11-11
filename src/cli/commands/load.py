"""CLI команды для загрузки промптов и тестов."""
import click

from ...core.prompt_loader import load_prompt_objects
from ...core.test_loader import load_testcase_objects


@click.group(help="Команды загрузки промптов и тестов")
def load() -> None:  # pragma: no cover - оболочка CLI
    pass


@load.command(name="prompts", help="Загрузить и проверить промпты")
def load_prompts_cmd() -> None:
    prompts = list(load_prompt_objects())
    click.echo(f"Загружено промптов: {len(prompts)}")


@load.command(name="tests", help="Загрузить и проверить тесты")
def load_tests_cmd() -> None:
    tests = list(load_testcase_objects())
    click.echo(f"Загружено тестов: {len(tests)}")
