from __future__ import annotations

from src.rules.config import RuleConfig


def normalize_module_weights(weights: dict[str, float]) -> dict[str, float]:
    """Return non-negative module weights normalized to sum to one."""
    cleaned = {module: max(float(weight), 0.0) for module, weight in weights.items()}
    total = sum(cleaned.values())
    if total == 0.0:
        return {module: 0.0 for module in cleaned}
    return {module: weight / total for module, weight in cleaned.items()}


def feature_prefix(feature_id: str) -> str:
    """Return the configured prefix portion of a feature identifier."""
    return feature_id.split("_", 1)[0]


def infer_module_name(feature_id: str, fallback: str, config: RuleConfig) -> str:
    """Infer the rule module from a feature ID prefix."""
    prefix = feature_prefix(feature_id)
    for module, prefixes in config.module_prefixes.items():
        if prefix in prefixes:
            return module
    return fallback


def feature_weight(feature_id: str, config: RuleConfig) -> float:
    """Return the configured feature weight for a feature prefix."""
    return config.feature_prefix_weights.get(feature_prefix(feature_id), 1.0)
