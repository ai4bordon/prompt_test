# REST API (FastAPI)

Базовый URL: `http://localhost:8000`

## Общие сведения

- Приложение: `src/web/app.py`
- Документация Swagger/OpenAPI (если включить): `/docs`, `/openapi.json`

## Конфигурация

### GET `/api/config/`
Возвращает текущие значения ключевых настроек (без секретов).

Пример ответа:
```json
{
  "default_provider": "openai",
  "default_openai_model": "gpt-4o",
  "default_anthropic_model": "claude-3-5-sonnet-20241022",
  "enable_advanced_metrics": true,
  "quality_weight": 1.0,
  "cost_weight": 0.1,
  "enable_rouge": true,
  "enable_embeddings_similarity": true,
  "enable_llm_judge": true,
  "llm_judge_model": "gpt-4o"
}
```

## Промпты и тесты

### GET `/api/prompts`
Возвращает список промптов (объекты `Prompt`).

### GET `/api/tests`
Возвращает список тест-кейсов (объекты `TestCase`).

### POST `/api/prompts/upload`
Загружает файл промптов.

- Формат: `multipart/form-data`, поле `file`.
- Файл сохраняется в `data/prompts/`.

### POST `/api/tests/upload`
Загружает файл тестов.

- Формат: `multipart/form-data`, поле `file`.
- Файл сохраняется в `data/tests/`.

## Запуск и отчёты

### POST `/api/run`
Запускает тестирование всех промптов по всем тестам.

Пример ответа (усечённо):
```json
{
  "count": 4,
  "results": [
    {
      "id": "...",
      "prompt_id": "sum-1",
      "test_case_id": "t1",
      "actual_output": "...",
      "metrics": { "accuracy": 0.0, "overall_score": 0.123, ... },
      "status": "success"
    }
  ]
}
```

### POST `/api/report`
Выполняет тесты и генерирует отчёты.

Ответ:
```json
{
  "markdown": "data/reports/report-web.md",
  "json": "data/reports/report-web.json"
}
```

## Сравнение промптов

### POST `/api/compare`
Запускает тесты и возвращает агрегированные метрики по промптам.

Пример ответа:
```json
[
  {
    "prompt_id": "sum-1",
    "count": 2,
    "avg_accuracy": 0.5,
    "avg_cost": 0.0002,
    "avg_execution_time": 0.8,
    "avg_relevance": 0.7,
    "avg_overall_score": 0.42
  }
]
```

## Оптимизация промптов

### POST `/api/optimize`
Анализирует каждый промпт и предлагает оптимизации.

Пример ответа:
```json
[
  {
    "prompt_id": "sum-1",
    "suggestions": [
      {
        "id": "opt-len-sum-1",
        "suggestion_type": "refactoring",
        "description": "...",
        "expected_improvement": 0.1,
        "confidence": 0.7
      }
    ],
    "optimized": { "id": "sum-1", "content": "..." }
  }
]
```
