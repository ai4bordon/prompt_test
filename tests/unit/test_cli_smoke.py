"""Smoke-тесты для CLI команд.
Мокаем тяжелые компоненты.
"""
from __future__ import annotations

from click.testing import CliRunner

from src.cli.main import cli


def test_cli_help():
    runner = CliRunner()
    result = runner.invoke(cli, ["--help"])
    assert result.exit_code == 0


def test_cli_load_smoke(monkeypatch):
    # Подменяем загрузчики, чтобы не требовать реальных файлов
    monkeypatch.setattr("src.core.prompt_loader.load_prompt_objects", lambda: [])
    monkeypatch.setattr("src.core.test_loader.load_testcase_objects", lambda: [])

    runner = CliRunner()
    result = runner.invoke(cli, ["load", "prompts"])
    assert result.exit_code == 0


def test_cli_run_smoke(monkeypatch):
    monkeypatch.setattr("src.core.prompt_loader.load_prompt_objects", lambda: [])
    monkeypatch.setattr("src.core.test_loader.load_testcase_objects", lambda: [])

    runner = CliRunner()
    result = runner.invoke(cli, ["run"])
    assert result.exit_code == 0


def test_cli_report_smoke(monkeypatch, tmp_path):
    monkeypatch.setattr("src.core.prompt_loader.load_prompt_objects", lambda: [])
    monkeypatch.setattr("src.core.test_loader.load_testcase_objects", lambda: [])

    runner = CliRunner()
    result = runner.invoke(cli, ["report"])
    assert result.exit_code == 0
