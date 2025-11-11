"""Вычисление метрик качества ответов.
"""
from __future__ import annotations

import math
from typing import Optional

import numpy as np
from rouge_score import rouge_scorer
from sentence_transformers import SentenceTransformer, util as st_util

from ..models.metrics import Metrics
from ..utils.config import settings
from ..services.openai_provider import OpenAIProvider
from ..services.anthropic_provider import AnthropicProvider


class MetricsCalculator:
    _rouge_scorer = None
    _emb_model = None

    def _get_rouge_scorer(self):
        if not self._rouge_scorer:
            self._rouge_scorer = rouge_scorer.RougeScorer(
                ["rougeL"], use_stemmer=True
            )
        return self._rouge_scorer

    def _get_emb_model(self):
        if not self._emb_model:
            # Лёгкая модель по умолчанию
            self._emb_model = SentenceTransformer(
                "sentence-transformers/all-MiniLM-L6-v2"
            )
        return self._emb_model

    def calculate(
        self,
        expected: Optional[str],
        actual: str,
        token_usage: Optional[int] = None,
        cost: Optional[float] = None,
        execution_time: Optional[float] = None,
    ) -> Metrics:
        """Вычислить набор метрик для одной пары ответов.

        Сейчас реализованы лёгкие эвристики (без внешних моделей):
        - accuracy: 1.0 если expected как подстрока в actual, иначе 0.0.
        - semantic_similarity: Jaccard по множествам слов (грубая оценка).
        - relevance: = semantic_similarity (MVP-приближение).
        - coherence: 1.0 если ответ непустой, иначе 0.0.
        Остальные поля зарезервированы под более сложные методы.
        """

        accuracy: Optional[float] = None
        semantic_sim: Optional[float] = None
        relevance: Optional[float] = None
        coherence: Optional[float] = None

        if expected:
            exp = expected.strip()
            act = actual.strip()
            if exp:
                accuracy = 1.0 if exp in act else 0.0

                # Jaccard-подобная метрика по словам как суррогат semantic similarity
                exp_words = set(exp.lower().split())
                act_words = set(act.lower().split())
                if exp_words and act_words:
                    inter = len(exp_words & act_words)
                    union = len(exp_words | act_words)
                    semantic_sim = inter / union if union else 0.0

        # Relevance как MVP: приравниваем к semantic_similarity, если она есть
        if semantic_sim is not None:
            relevance = semantic_sim

        # Coherence как простая эвристика: непустой, достаточно длинный ответ
        coherence = 1.0 if actual and len(actual.split()) >= 3 else 0.0

        metrics = Metrics(
            accuracy=accuracy,
            relevance=relevance,
            coherence=coherence,
            token_usage=token_usage,
            cost=cost,
            execution_time=execution_time,
            semantic_similarity=semantic_sim,
        )

        # ROUGE-L
        if (
            settings.enable_rouge
            and expected
            and actual
            and expected.strip()
            and actual.strip()
        ):
            scorer = self._get_rouge_scorer()
            r = scorer.score(expected, actual)["rougeL"]
            if metrics.rouge_scores is None:
                metrics.rouge_scores = {}
            metrics.rouge_scores["rougeL_f"] = float(r.fmeasure)

        # Embeddings similarity (косинус)
        if (
            settings.enable_embeddings_similarity
            and expected
            and actual
            and expected.strip()
            and actual.strip()
        ):
            model = self._get_emb_model()
            emb_exp = model.encode(expected, convert_to_tensor=True)
            emb_act = model.encode(actual, convert_to_tensor=True)
            sim = float(st_util.cos_sim(emb_exp, emb_act).item())
            # Используем как более точную semantic_similarity и relevance
            metrics.semantic_similarity = sim
            metrics.relevance = sim

        # Placeholder для BERTScore — можно реализовать через соответствующую библиотеку
        # if settings.enable_bert_score:
        #     ...

        # LLM-as-a-judge (синхронная обертка над async для простоты интеграции)
        if (
            settings.enable_llm_judge
            and expected
            and actual
            and expected.strip()
            and actual.strip()
        ):
            try:
                import asyncio

                metrics.llm_judge_score = asyncio.run(
                    self._llm_judge_score(expected, actual)
                )
            except RuntimeError:
                # Если event loop уже запущен (например, внутри async контекста), пропускаем
                pass

        # Композитный скор (обновленный с учетом llm_judge_score при наличии)
        if settings.enable_advanced_metrics:
            q_parts = []
            if metrics.accuracy is not None:
                q_parts.append(metrics.accuracy)
            if metrics.relevance is not None:
                q_parts.append(metrics.relevance)
            if metrics.coherence is not None:
                q_parts.append(metrics.coherence)
            if metrics.llm_judge_score is not None:
                q_parts.append(metrics.llm_judge_score)

            q = sum(q_parts) / len(q_parts) if q_parts else 0.0
            c = metrics.cost or 0.0
            metrics.overall_score = (
                settings.quality_weight * q - settings.cost_weight * c
            )

        return metrics

    async def _llm_judge_score(self, expected: str, actual: str) -> float:
        """Запросить оценку качества ответа у LLM-as-a-judge.

        Возвращает число в диапазоне [0, 1]. В случае ошибки возвращает 0.0.
        """

        try:
            model = settings.llm_judge_model
            prompt = (
                "You are a strict evaluator. Compare the MODEL_ANSWER to the EXPECTED_ANSWER "
                "and return a single float score between 0 and 1 (higher is better), "
                "no text, only the number.\n\n"
                f"EXPECTED_ANSWER:\n{expected}\n\nMODEL_ANSWER:\n{actual}"
            )

            # Выбор провайдера по имени модели (простое эвристическое правило)
            if model.startswith("gpt-"):
                provider = OpenAIProvider(model=model)
            else:
                provider = AnthropicProvider(model=model)

            resp = await provider.generate(prompt)
            raw = str(resp.get("output", "")).strip()
            try:
                score = float(raw)
            except ValueError:
                # Пытаемся вытащить первое число из текста
                import re

                m = re.search(r"([01](?:\.\d+)?)", raw)
                score = float(m.group(1)) if m else 0.0

            # Нормализуем в [0,1]
            if score < 0:
                score = 0.0
            if score > 1:
                score = 1.0
            return score
        except Exception:  # noqa: BLE001
            return 0.0
