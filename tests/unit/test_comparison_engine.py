"""Тесты для ComparisonEngine."""
from src.core.comparison_engine import ComparisonEngine, PromptStats
from src.models.metrics import Metrics
from src.models.test_result import TestResult


def test_comparison_engine_aggregates():
    engine = ComparisonEngine()
    r1 = TestResult(
        id="1",
        prompt_id="p1",
        test_case_id="t1",
        actual_output="",
        metrics=Metrics(accuracy=1.0, cost=0.0, execution_time=0.1),
        execution_time=0.1,
        cost=0.0,
        status="success",
    )
    r2 = TestResult(
        id="2",
        prompt_id="p1",
        test_case_id="t2",
        actual_output="",
        metrics=Metrics(accuracy=0.0, cost=0.0, execution_time=0.1),
        execution_time=0.1,
        cost=0.0,
        status="success",
    )
    stats = engine.aggregate([r1, r2])
    assert isinstance(stats[0], PromptStats)
    assert stats[0].avg_accuracy == 0.5
    assert stats[0].avg_cost == 0.0
    assert stats[0].avg_execution_time == 0.1
