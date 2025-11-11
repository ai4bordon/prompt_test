"""Точка входа для CLI-интерфейса.
"""
import click

from .commands.load import load
from .commands.report import report_cmd
from .commands.run import run_cmd
from .commands.optimize import optimize_cmd
from .commands.compare import compare_cmd


@click.group()
def cli() -> None:  # pragma: no cover - оболочка CLI
    """Корневой CLI для системы тестирования промптов."""


cli.add_command(load)
cli.add_command(run_cmd)
cli.add_command(report_cmd)
cli.add_command(optimize_cmd)
cli.add_command(compare_cmd)


if __name__ == "__main__":  # pragma: no cover
    cli()
