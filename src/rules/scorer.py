from __future__ import annotations

from src.engine.feature_engine import FeatureResult
from src.rules.config import RuleConfig, load_rule_config
from src.rules.evidence import EvidenceItem, build_evidence
from src.rules.weights import normalize_module_weights


def score_module(
    module_name: str,
    features: list[FeatureResult],
    config: RuleConfig | None = None,
) -> float:
    """Score a module as a weighted average of normalized evidence."""
    active_config = config or load_rule_config()
    evidence_items = [build_evidence(feature, active_config) for feature in features]
    module_evidence = [
        item for item in evidence_items if item.module == module_name
    ]
    return score_module_evidence(module_name, module_evidence, active_config)


def score_module_evidence(
    module_name: str,
    evidence_items: list[EvidenceItem],
    config: RuleConfig,
) -> float:
    """Score a module from precomputed evidence items."""
    if not evidence_items:
        return config.defaults["missing_module_score"]

    weighted_sum = 0.0
    total_weight = 0.0
    for item in evidence_items:
        effective_weight = item.weight * item.confidence
        weighted_sum += item.contribution * effective_weight
        total_weight += effective_weight

    if total_weight == 0.0:
        return config.defaults["missing_module_score"]
    return float(max(0.0, min(1.0, weighted_sum / total_weight)))


def aggregate_rule_score(module_scores: dict[str, float], config: RuleConfig) -> float:
    """Aggregate module scores into the final rule score."""
    weights = normalize_module_weights(config.module_weights)
    weighted_sum = 0.0
    total_weight = 0.0
    for module, weight in weights.items():
        weighted_sum += (
            module_scores.get(module, config.defaults["missing_module_score"]) * weight
        )
        total_weight += weight
    if total_weight == 0.0:
        return config.defaults["missing_module_score"]
    return float(max(0.0, min(1.0, weighted_sum / total_weight)))
