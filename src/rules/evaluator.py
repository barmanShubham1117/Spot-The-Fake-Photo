from __future__ import annotations

from src.engine.feature_engine import FeatureResult
from src.rules.config import RuleConfig
from src.rules.evidence import EvidenceItem, build_evidence
from src.rules.scorer import aggregate_rule_score, score_module_evidence


def evaluate_thresholds(
    features: list[FeatureResult],
    config: RuleConfig,
) -> list[EvidenceItem]:
    """Build evidence items for all features."""
    return [build_evidence(feature, config) for feature in features]


def score_modules(
    evidence_items: list[EvidenceItem],
    config: RuleConfig,
) -> dict[str, float]:
    """Score every configured module, using defaults for missing modules."""
    scores: dict[str, float] = {}
    for module in config.module_weights:
        module_items = [item for item in evidence_items if item.module == module]
        scores[module] = score_module_evidence(module, module_items, config)
    return scores


def evaluate_rule_score(
    features: list[FeatureResult],
    config: RuleConfig,
) -> tuple[float, dict[str, float], list[EvidenceItem]]:
    """Evaluate evidence and return the aggregate rule score."""
    evidence_items = evaluate_thresholds(features, config)
    module_scores = score_modules(evidence_items, config)
    return aggregate_rule_score(module_scores, config), module_scores, evidence_items
