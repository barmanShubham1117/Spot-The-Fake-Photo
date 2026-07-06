from __future__ import annotations

from typing import Any

from src.rules.config import RuleConfig
from src.rules.evidence import EvidenceItem


def _format_item(item: EvidenceItem) -> dict[str, Any]:
    return {
        "feature_id": item.feature_id,
        "module": item.module,
        "value": item.value,
        "contribution": item.contribution,
        "label": item.label,
        "confidence": item.confidence,
        "strength": item.metadata["strength"],
    }


def generate_explanation(
    result: Any,
    config: RuleConfig | None = None,
) -> dict[str, Any]:
    """Generate a human-readable explanation payload for a rule result."""
    active_config = config or result.config
    top_modules = sorted(
        result.module_scores.items(),
        key=lambda item: abs(item[1] - 0.5),
        reverse=True,
    )[: active_config.top_module_count]
    positive = result.supporting_features[: active_config.top_feature_count]
    negative = result.opposing_features[: active_config.top_feature_count]

    return {
        "prediction": (
            "screen"
            if result.rule_score >= active_config.decision_threshold
            else "real"
        ),
        "top_modules": [
            {"module": module, "score": score} for module, score in top_modules
        ],
        "top_positive_features": [_format_item(item) for item in positive],
        "top_negative_features": [_format_item(item) for item in negative],
        "triggered_thresholds": [_format_item(item) for item in positive + negative],
        "evidence_summary": {
            "supporting_count": len(result.supporting_features),
            "opposing_count": len(result.opposing_features),
        },
    }
