"""Модель метрик качества ответа."""
from dataclasses import dataclass
from typing import Dict, Optional


@dataclass
class Metrics:
    """Набор метрик качества для одного ответа."""

    accuracy: Optional[float] = None
    relevance: Optional[float] = None
    coherence: Optional[float] = None
    token_usage: Optional[int] = None
    cost: Optional[float] = None
    execution_time: Optional[float] = None
    semantic_similarity: Optional[float] = None
    bert_score: Optional[float] = None
    llm_judge_score: Optional[float] = None
    rouge_scores: Optional[Dict[str, float]] = None
    overall_score: Optional[float] = None
