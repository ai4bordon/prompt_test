"""Тесты для PromptAnalyzer."""
from src.core.prompt_analyzer import PromptAnalyzer
from src.models.prompt import Prompt


def test_prompt_analyzer_adds_few_shot():
    analyzer = PromptAnalyzer()
    p = Prompt(id="1", name="t", content="Тест", model="gpt-4")
    suggestions = analyzer.analyze(p)
    assert any(s.suggestion_type == "few_shot" for s in suggestions)
