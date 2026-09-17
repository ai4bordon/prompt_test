"""Тесты для ReportGenerator."""
from __future__ import annotations

from pathlib import Path

from src.core.report_generator import ReportGenerator
from src.models.metrics import Metrics
from src.models.test_result import TestResult


def _dummy_results():
    return [
        TestResult(
            id="1",
            prompt_id="p1",
            test_case_id="t1",
            actual_output="ok",
            metrics=Metrics(accuracy=1.0),
            execution_time=0.1,
            cost=0.0,
            status="success",
        )
    ]


def test_report_generator_markdown(tmp_path):
    rg = ReportGenerator(out_dir=str(tmp_path))
    path = rg.to_markdown(_dummy_results(), "report.md")
    assert path.exists()
    content = path.read_text(encoding="utf-8")
    assert "Отчет по качеству промптов" in content


def test_report_generator_json(tmp_path):
    rg = ReportGenerator(out_dir=str(tmp_path))
    path = rg.to_json(_dummy_results(), "report.json")
    assert path.exists()
    content = path.read_text(encoding="utf-8")
    assert "\"prompt_id\": \"p1\"" in content
