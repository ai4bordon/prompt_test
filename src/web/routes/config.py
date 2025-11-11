from __future__ import annotations

from fastapi import APIRouter

from ...utils.config import settings

router = APIRouter()


@router.get("/")
async def get_config() -> dict:
    # Возвращаем только безопасные для UI поля
    return {
        "default_provider": settings.default_provider,
        "default_openai_model": settings.default_openai_model,
        "default_anthropic_model": settings.default_anthropic_model,
        "enable_advanced_metrics": settings.enable_advanced_metrics,
        "quality_weight": settings.quality_weight,
        "cost_weight": settings.cost_weight,
        "enable_rouge": getattr(settings, "enable_rouge", False),
        "enable_embeddings_similarity": getattr(
            settings, "enable_embeddings_similarity", False
        ),
        "enable_llm_judge": getattr(settings, "enable_llm_judge", False),
        "llm_judge_model": getattr(settings, "llm_judge_model", ""),
    }
