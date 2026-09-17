"""Тесты для загрузчика промптов."""
from src.core.prompt_loader import load_prompt_objects


def test_load_prompt_objects_empty(tmp_path, monkeypatch):
    # Перенаправляем директорию данных на пустую
    monkeypatch.chdir(tmp_path)
    prompts = load_prompt_objects()
    assert prompts == []
