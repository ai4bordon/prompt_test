"""Утилиты для работы с конфигурацией.
Все комментарии на русском языке.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class Settings:
    """Глобальные настройки системы.

    Значения читаются из переменных окружения с разумными умолчаниями.
    """

    openai_api_key: Optional[str]
    anthropic_api_key: Optional[str]
    default_provider: str
    default_openai_model: str
    default_anthropic_model: str
    db_path: str
    enable_advanced_metrics: bool
    quality_weight: float
    cost_weight: float
    enable_rouge: bool
    enable_bert_score: bool
    enable_embeddings_similarity: bool
    enable_llm_judge: bool
    llm_judge_model: str

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
            default_provider=os.getenv("PROMPT_TEST_PROVIDER", "openai"),
            default_openai_model=os.getenv("OPENAI_MODEL", "gpt-4"),
            default_anthropic_model=os.getenv(
                "ANTHROPIC_MODEL", "claude-3-opus-20240229"
            ),
            db_path=os.getenv("PROMPT_TEST_DB_PATH", "data/results/results.db"),
            enable_advanced_metrics=os.getenv("PROMPT_TEST_ENABLE_ADV_METRICS", "0")
            in {"1", "true", "yes"},
            quality_weight=float(os.getenv("PROMPT_TEST_QUALITY_WEIGHT", "1.0")),
            cost_weight=float(os.getenv("PROMPT_TEST_COST_WEIGHT", "0.1")),
            enable_rouge=os.getenv("PROMPT_TEST_ENABLE_ROUGE", "0")
            in {"1", "true", "yes"},
            enable_bert_score=os.getenv("PROMPT_TEST_ENABLE_BERTSCORE", "0")
            in {"1", "true", "yes"},
            enable_embeddings_similarity=os.getenv("PROMPT_TEST_ENABLE_EMB_SIM", "0")
            in {"1", "true", "yes"},
            enable_llm_judge=os.getenv("PROMPT_TEST_ENABLE_LLM_JUDGE", "0")
            in {"1", "true", "yes"},
            llm_judge_model=os.getenv("PROMPT_TEST_LLM_JUDGE_MODEL", "gpt-4"),
        )


settings = Settings.from_env()
