"""CLI команда для оптимизации промптов."""
import click

from ...core.prompt_analyzer import PromptAnalyzer
from ...core.optimization_engine import OptimizationEngine
from ...core.prompt_loader import load_prompt_objects


@click.command(name="optimize", help="Предложить оптимизации для всех промптов")
def optimize_cmd() -> None:  # pragma: no cover - оболочка CLI
    prompts = load_prompt_objects()
    analyzer = PromptAnalyzer()
    engine = OptimizationEngine()

    for p in prompts:
        suggestions = analyzer.analyze(p)
        if not suggestions:
            continue
        optimized = engine.apply(p, suggestions)
        click.echo(f"Промпт {p.id}: предложено {len(suggestions)} оптимизаций")
        # Для MVP выводим только информацию, без записи в файлы
