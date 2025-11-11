# Prompt Test Lab

[![CI](https://github.com/ai4bordon/prompt_test/actions/workflows/ci.yml/badge.svg)](https://github.com/ai4bordon/prompt_test/actions)
[![Coverage](https://img.shields.io/badge/coverage-passing-brightgreen)](#)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](#)

Автоматизированная система тестирования, оценки, сравнения и оптимизации промптов для LLM (OpenAI, Anthropic и др.).

Проект ориентирован на:
- разработчиков промптов,
- ML/LLM-инженеров,
- команды, которым нужна прозрачная и воспроизводимая оценка качества промптов.

## Основные возможности

- Загрузка промптов и тест-кейсов (JSON/YAML) из `data/prompts` и `data/tests`.
- Автоматический прогон промптов по тест-кейсам через абстракцию провайдеров LLM.
- Вычисление набора метрик качества, стоимости и производительности.
- LLM-as-a-judge (опционально) для более точной оценки качества.
- Генерация отчётов (Markdown + JSON) для аудита и аналитики.
- Сравнительный анализ промптов по агрегированным метрикам.
- Автоматическая оптимизация промптов (эвристики, предложения по улучшению).
- CLI и веб-дэшборд для управления всем пайплайном.

## Стек технологий

Основной стек проекта:
- Язык: Python 3.11+
- Веб-фреймворк: FastAPI (REST API + дэшборд)
- CLI: click
- Тестирование: pytest
- Форматы данных: YAML, JSON
- Метрики и NLP:
  - `rouge-score` — ROUGE-L и др.
  - `sentence-transformers` — эмбеддинги для семантического сходства
- Провайдеры LLM:
  - OpenAI (`openai`)
  - Anthropic (`anthropic`)
- Асинхронность и HTTP:
  - `aiohttp`/`httpx` (по мере интеграции)
- Конфигурация: переменные окружения + `.env`
- Логи и утилиты: собственные модули в `src/utils`

## Структура проекта

- `src/models` — модели данных: `Prompt`, `TestCase`, `TestResult`, `Metrics`, `OptimizationSuggestion`.
- `src/core` — ядро:
  - загрузка данных (`storage`, `prompt_loader`, `test_loader`),
  - исполнение (`TestExecutor`),
  - метрики (`MetricsCalculator`),
  - отчёты (`ReportGenerator`),
  - сравнение (`ComparisonEngine`),
  - анализ и оптимизация (`PromptAnalyzer`, `OptimizationEngine`).
- `src/services` — провайдеры LLM (`OpenAIProvider`, `AnthropicProvider`, `provider_factory`).
- `src/cli` — CLI-команды (`load`, `run`, `report`, `compare`, `optimize`).
- `src/web` — FastAPI-приложение и простой HTML/JS-дэшборд.
- `data/` — примеры промптов и тестов, результаты и отчёты (локальные артефакты).
- `docs/` — документация по архитектуре, метрикам и API.
- `specs/` — внутренние спецификации и планы (необязательно для продакшена).
- `tests/` — модульные тесты (локально, для CI).

## Установка и запуск 

### 1. Клонирование репозитория

```bash
git clone https://github.com/ai4bordon/prompt_test.git
cd prompt_test
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
.venv/Scripts/activate  # Windows (PowerShell: .venv/Scripts/Activate.ps1)
# или
source .venv/bin/activate  # Linux / macOS
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Настройка переменных окружения

Создайте файл `.env` в корне (по образцу), например:

```env
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=...
PROMPT_TEST_PROVIDER=openai
PROMPT_TEST_ENABLE_ADV_METRICS=1
PROMPT_TEST_ENABLE_ROUGE=1
PROMPT_TEST_ENABLE_EMB_SIM=1
PROMPT_TEST_ENABLE_LLM_JUDGE=0
```

Если ключей нет — базовый функционал (MVP-метрики, отчёты, сравнение) всё равно работает.

### 5. Примеры запуска

- Проверить тесты:
  ```bash
  pytest
  ```
- CLI пайплайн:
  ```bash
  python -m src.cli.main load prompts
  python -m src.cli.main load tests
  python -m src.cli.main run
  python -m src.cli.main report
  python -m src.cli.main compare
  python -m src.cli.main optimize
  ```
- Запуск веб-дэшборда:
  ```bash
  uvicorn src.web.app:app --reload
  ```
  Далее открыть в браузере `http://localhost:8000/`.

---

## Метрики 

Система считает несколько типов метрик. Идея: не только "угадал/не угадал", а полный профиль качества, стоимости и скорости.

### 1. Accuracy (точность)
- Показывает, насколько ответ совпадает с ожидаемым.
- В текущем MVP:
  - 1.0 — если `expected_output` входит в ответ как подстрока.
  - 0.0 — иначе.
  - Представьте тест с эталонным ответом. Если модель сказала то, что вы ожидали (или содержит это явно), метрика = 1.0.

### 2. Relevance (релевантность)
- Насколько ответ "по делу" относительно ожидаемого.
- Может строиться на основе семантического сходства.
- В текущей реализации:
  - если включены семантические метрики, relevance ≈ `semantic_similarity`.
  - Даже если ответ не совпал дословно, но говорит о том же самом — relevance будет высокой.

### 3. Coherence (связанность)
- Показывает, насколько ответ выглядит осмысленным.
- MVP-эвристика:
  - 1.0, если ответ не пустой и в нём ≥ 3 слов.
  - 0.0 иначе.
  - Это простой фильтр против пустых/обрезанных ответов.

### 4. Semantic similarity (семантическое сходство)
- Измеряет близость смысла ответа к ожидаемому.
- Варианты:
  - Jaccard-подобная мера по словам (без внешних моделей).
  - (Опционально) косинусное сходство эмбеддингов (`PROMPT_TEST_ENABLE_EMB_SIM=1`).
  - Если ответ переформулирован, но смысл сохранён, эта метрика будет высокой, даже если accuracy=0.0.

### 5. ROUGE (rouge_scores)
- Классические метрики сравнения текстов по n-граммам.
- Включается флагом `PROMPT_TEST_ENABLE_ROUGE`.
- Сейчас используется ROUGE-L F-score (`rougeL_f`).
  - Хорошо подходит для задач суммаризации: чем больше пересечение важных фраз, тем выше метрика.

### 6. LLM Judge Score (llm_judge_score)
- Оценка качества от самой LLM (LLM-as-a-judge).
- Включается флагом `PROMPT_TEST_ENABLE_LLM_JUDGE`.
- Как работает (упрощённо):
  - Отдельная модель получает `EXPECTED_ANSWER` и `MODEL_ANSWER`.
  - Инструкция просит выдать число от 0 до 1, где 1 — идеально.
  - Это как эксперт, который читает ответ и ставит оценку по понятным критериям.
  - Позволяет учитывать качественные аспекты, которые сложно формализовать правилами.

### 7. Token Usage (token_usage)
- Сколько токенов израсходовано на запрос+ответ (оценка).
- Важно для контроля стоимости и лимитов API.

### 8. Cost (стоимость)
- Денежная оценка запроса (на основе `token_usage` и цены за 1K токенов).
  - Помогает увидеть, какие промпты дают примерно такое же качество, но стоят дешевле.

### 9. Execution Time (execution_time)
- Время выполнения запроса.
- Используется для оценки производительности промптов/моделей.

### 10. Overall Score (integral)
- Интегральный скор, который сочетает качество и стоимость.
- Включается `PROMPT_TEST_ENABLE_ADV_METRICS=1`.
- Принцип (упрощённо):
  1. Берём доступные метрики качества: `accuracy`, `relevance`, `coherence`, `llm_judge_score`.
  2. Считаем их среднее — это общий показатель качества.
  3. Вычитаем штраф за стоимость: `overall = quality_weight * quality - cost_weight * cost`.
  - Высокий overall_score = хороший баланс "качественно и недорого".
  - Можно сортировать промпты по этому значению и выбирать лучшие.

Если коротко: система не привязана к одной метрике. Ты можешь комбинировать простые правила, семантику и оценки от LLM, чтобы честно сравнивать промпты между собой.

## Настройки

Конфигурация читается из переменных окружения (`src/utils/config.py`). Рекомендуется использовать `.env` (локально, в репозиторий не коммитится).

Ключевые переменные:

- Провайдеры:
  - `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`
  - `PROMPT_TEST_PROVIDER` — `openai` / `anthropic`.
  - `OPENAI_MODEL`, `ANTHROPIC_MODEL` — модели по умолчанию.

- Метрики и скоринг:
  - `PROMPT_TEST_ENABLE_ADV_METRICS` — вкл/выкл композитного скора.
  - `PROMPT_TEST_QUALITY_WEIGHT`, `PROMPT_TEST_COST_WEIGHT` — веса для `overall_score`.
  - `PROMPT_TEST_ENABLE_ROUGE` — ROUGE.
  - `PROMPT_TEST_ENABLE_EMB_SIM` — семантика по эмбеддингам.
  - `PROMPT_TEST_ENABLE_LLM_JUDGE` — LLM-as-a-judge.
  - `PROMPT_TEST_LLM_JUDGE_MODEL` — модель-судья (например, `gpt-4o`).

## CLI

Подробности — `docs/api/cli.md`.

Примеры:

```bash
python -m src.cli.main load prompts
python -m src.cli.main load tests
python -m src.cli.main run
python -m src.cli.main report
python -m src.cli.main compare
python -m src.cli.main optimize
```

## REST API и дэшборд

Подробности — `docs/api/rest-api.md`.

Запуск веб-приложения:

```bash
uvicorn src.web.app:app --reload
```

Основные эндпоинты:
- `/` — HTML-дэшборд
- `/api/config/` — конфиг
- `/api/prompts`, `/api/tests` — данные
- `/api/run`, `/api/report`, `/api/compare`, `/api/optimize` — пайплайн

## Дорожная карта

### MVP (Сделано)
- [x] Загрузка промптов и тестов из файлов (JSON/YAML).
- [x] Асинхронный `TestExecutor` с провайдерами OpenAI/Anthropic.
- [x] Базовые метрики (accuracy, coherence, semantic, cost, time).
- [x] Генерация отчётов (Markdown + JSON).
- [x] Сравнение промптов по агрегированным метрикам.
- [x] Эвристическая оптимизация промптов.
- [x] CLI-команды для основного пайплайна.
- [x] Простой веб-дэшборд на FastAPI.
- [x] Опциональные продвинутые метрики (ROUGE, emb-sim, LLM-as-a-judge) с флагами.
- [x] Полный комплект unit-тестов (green).

### Ближайшие улучшения
- [ ] Расширить LLM-as-a-judge (контекст, критерии, несколько аспектов оценки).
- [ ] Добавить реальную поддержку BERTScore (по флагу).
- [ ] Конфигурация через REST (PATCH `/api/config`) с валидацией.
- [ ] Улучшить UI дэшборда (фильтры, сортировки, графики, выбор лучшего промпта).
- [ ] Добавить кэширование и хранение результатов в SQLite (`db_path`).
- [ ] Встроить ограничение скорости и ретраи для провайдеров.

### Среднесрочная перспектива
- [ ] Поддержка нескольких окружений и профилей (dev/stage/prod).
- [ ] Интеграция с CI/CD: автоматический прогон промпт-тестов при изменениях.
- [ ] Поддержка дополнительных LLM-провайдеров.
- [ ] Плагинная система для метрик и правил оптимизации.

### Долгосрочные цели
- [ ] Полноценный "Prompt QA Platform" с версионированием промптов.
- [ ] UI для конструкторов промптов и A/B тестирования.
- [ ] Экспорт/импорт проектов и отчётов.

## Как начать

1. Установить зависимости:
   ```bash
   pip install -r requirements.txt
   ```
2. Настроить `.env` (ключи OpenAI/Anthropic, флаги метрик).
3. Добавить промпты и тесты в `data/prompts` и `data/tests`.
4. Запустить тесты:
   ```bash
   pytest
   ```
5. Использовать CLI или веб-дэшборд для анализа и оптимизации промптов.

## Репозиторий

Официальный репозиторий: https://github.com/ai4bordon/prompt_test



