"""Тесты для загрузчика тест-кейсов."""
from src.core.test_loader import load_testcase_objects


def test_load_testcase_objects_empty(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    cases = load_testcase_objects()
    assert cases == []
