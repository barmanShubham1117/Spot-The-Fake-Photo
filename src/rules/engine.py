from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any

from src.engine.feature_engine import UnifiedFeatureVector
from src.rules.config import RuleConfig, load_rule_config
from src.rules.evaluator import evaluate_rule_score
from src.rules.evidence import EvidenceItem, split_evidence
from src.rules.explanation import generate_explanation


@dataclass(frozen=True)
class RuleEngineResult:
    """Rule-engine score and explanation contract."""

    rule_score: float
    module_scores: dict[str, float]
    supporting_features: list[EvidenceItem]
    opposing_features: list[EvidenceItem]
    explanation: dict[str, Any]
    metadata: dict[str, Any]
    config: RuleConfig = field(repr=False, compare=False)


def evaluate(
    features: UnifiedFeatureVector,
    config: RuleConfig | None = None,
) -> RuleEngineResult:
    """Evaluate a unified handcrafted feature vector with deterministic rules."""
    start = time.perf_counter()
    active_config = config or load_rule_config()
    rule_score, module_scores, evidence_items = evaluate_rule_score(
        features.features,
        active_config,
    )
    supporting, opposing = split_evidence(evidence_items)
    duration_ms = (time.perf_counter() - start) * 1000.0

    result = RuleEngineResult(
        rule_score=rule_score,
        module_scores=module_scores,
        supporting_features=supporting,
        opposing_features=opposing,
        explanation={},
        metadata={
            "source": "rule_engine",
            "feature_count": features.feature_count,
            "evaluation_time_ms": duration_ms,
            "registry_version": features.registry_version,
        },
        config=active_config,
    )
    explanation = generate_explanation(result, active_config)
    return RuleEngineResult(
        rule_score=result.rule_score,
        module_scores=result.module_scores,
        supporting_features=result.supporting_features,
        opposing_features=result.opposing_features,
        explanation=explanation,
        metadata=result.metadata,
        config=active_config,
    )
