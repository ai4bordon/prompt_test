"""Работа с файловым хранилищем для промптов и тестов.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Iterable, List

import yaml  # type: ignore

from ..utils.logger import logger


PROMPTS_DIR = Path("data/prompts")
TESTS_DIR = Path("data/tests")


def load_yaml_or_json(path: Path) -> Any:
    """Загрузить данные из YAML или JSON файла."""

    if path.suffix.lower() in {".yaml", ".yml"}:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    if path.suffix.lower() == ".json":
        return json.loads(path.read_text(encoding="utf-8"))
    raise ValueError(f"Неподдерживаемый формат файла: {path}")


def list_prompt_files() -> Iterable[Path]:
    """Перечислить все файлы промптов."""

    if not PROMPTS_DIR.exists():
        return []
    # Используем последовательное объединение, чтобы избежать TypeError для оператора |
    files = []
    files.extend(PROMPTS_DIR.glob("*.yaml"))
    files.extend(PROMPTS_DIR.glob("*.yml"))
    files.extend(PROMPTS_DIR.glob("*.json"))
    return files


def list_test_files() -> Iterable[Path]:
    """Перечислить все файлы тестов."""

    if not TESTS_DIR.exists():
        return []
    files = []
    files.extend(TESTS_DIR.glob("*.json"))
    files.extend(TESTS_DIR.glob("*.yaml"))
    files.extend(TESTS_DIR.glob("*.yml"))
    return files


def load_prompts() -> List[Dict[str, Any]]:
    """Загрузить все промпты из директории."""

    prompts: List[Dict[str, Any]] = []
    for path in list_prompt_files():
        try:
            data = load_yaml_or_json(path)
            if isinstance(data, dict):
                prompts.append(data)
            elif isinstance(data, list):
                prompts.extend([p for p in data if isinstance(p, dict)])
        except Exception as exc:  # noqa: BLE001
            logger.error("Ошибка загрузки промпта из %s: %s", path, exc)
    return prompts


def load_tests() -> List[Dict[str, Any]]:
    """Загрузить все тестовые случаи из директории."""

    tests: List[Dict[str, Any]] = []
    for path in list_test_files():
        try:
            data = load_yaml_or_json(path)
            if isinstance(data, dict):
                tests.append(data)
            elif isinstance(data, list):
                tests.extend([t for t in data if isinstance(t, dict)])
        except Exception as exc:  # noqa: BLE001
            logger.error("Ошибка загрузки теста из %s: %s", path, exc)
    return tests
