# CLI API

Точка входа: `src/cli/main.py`

## Общий вид

```bash
python -m src.cli.main [команда]
```

## Команды

### `load`
Группа команд для загрузки и проверки данных.

- `load prompts`
  - Загружает промпты из `data/prompts` и выводит количество найденных.

- `load tests`
  - Загружает тест-кейсы из `data/tests` и выводит количество найденных.

### `run`

Запускает все промпты по всем тест-кейсам.

- Использует `TestExecutor`.
- Вывод: количество сгенерированных `TestResult`.

### `report`

Запускает тесты и формирует отчёты.

- Markdown: `data/reports/report.md`
- JSON: `data/reports/report.json`

### `compare`

Запускает тесты и выводит агрегированные метрики по промптам.

- Использует `ComparisonEngine`.

### `optimize`

Анализирует промпты и предлагает оптимизации.

- Использует `PromptAnalyzer` и `OptimizationEngine`.
- Выводит количество предложений для каждого промпта.
