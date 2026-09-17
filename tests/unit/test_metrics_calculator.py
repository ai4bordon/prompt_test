"""Тесты для MetricsCalculator."""
from src.core.metrics_calculator import MetricsCalculator


def test_metrics_calculator_exact_match():
    calc = MetricsCalculator()
    m = calc.calculate(expected="ok", actual="ok")
    assert m.accuracy == 1.0


def test_metrics_calculator_mismatch():
    calc = MetricsCalculator()
    m = calc.calculate(expected="ok", actual="no")
    assert m.accuracy == 0.0
