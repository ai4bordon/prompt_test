from __future__ import annotations

import asyncio
from typing import List

from fastapi import APIRouter

from ...core.prompt_loader import load_prompt_objects
from ...core.test_loader import load_testcase_objects
from ...core.test_executor import TestExecutor
from ...core.report_generator import ReportGenerator
from ...core.comparison_engine import ComparisonEngine

router = APIRouter()


@router.post("/run")
async def run_all() -> dict:
    prompts = load_prompt_objects()
    tests = load_testcase_objects()
    executor = TestExecutor()

    results = await executor.run_tests(prompts, tests)
    return {
        "count": len(results),
        "results": [r.__dict__ for r in results],
    }


@router.post("/report")
async def generate_report() -> dict:
    prompts = load_prompt_objects()
    tests = load_testcase_objects()
    executor = TestExecutor()
    reporter = ReportGenerator()

    results = await executor.run_tests(prompts, tests)
    md_path = reporter.to_markdown(results, "report-web.md")
    json_path = reporter.to_json(results, "report-web.json")
    return {"markdown": str(md_path), "json": str(json_path)}


@router.post("/compare")
async def compare_prompts() -> List[dict]:
    prompts = load_prompt_objects()
    tests = load_testcase_objects()
    executor = TestExecutor()
    engine = ComparisonEngine()

    results = await executor.run_tests(prompts, tests)
    stats = engine.aggregate(results)
    return [s.__dict__ for s in stats]


@router.post("/optimize")
async def optimize_prompts() -> List[dict]:
    from ...core.prompt_analyzer import PromptAnalyzer
    from ...core.optimization_engine import OptimizationEngine

    prompts = load_prompt_objects()
    analyzer = PromptAnalyzer()
    engine = OptimizationEngine()

    output = []
    for p in prompts:
        suggestions = analyzer.analyze(p)
        optimized = engine.apply(p, suggestions) if suggestions else p
        output.append(
            {
                "prompt_id": p.id,
                "suggestions": [s.__dict__ for s in suggestions],
                "optimized": optimized.__dict__,
            }
        )
    return output
