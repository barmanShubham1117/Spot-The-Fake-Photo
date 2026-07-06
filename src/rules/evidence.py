from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from src.engine.feature_engine import FeatureResult
from src.rules.config import RuleConfig
from src.rules.thresholds import classify_evidence, is_real_evidence, is_screen_evidence
from src.rules.weights import feature_weight, infer_module_name


@dataclass(frozen=True)
class EvidenceItem:
    """A single rule-engine evidence contribution."""

    feature_id: str
    module: str
    value: float
    contribution: float
    weight: float
    confidence: float
    label: str
    direction: str
    metadata: dict[str, Any]


def sanitize_feature(feature: FeatureResult, config: RuleConfig) -> FeatureResult:
    """Clamp invalid feature values and record validation metadata."""
    default_value = config.defaults["feature_value"]
    penalty = config.defaults["invalid_confidence_penalty"]
    value = feature.normalized_value
    raw_value = feature.raw_value
    status = feature.status
    metadata = dict(feature.metadata)

    if not isinstance(value, (int, float)) or value != value:
        value = default_value
        raw_value = default_value
        status = "defaulted"
        metadata["rule_validation"] = "invalid_value"
    else:
        value = float(max(0.0, min(1.0, value)))

    confidence = float(max(0.0, min(1.0, feature.confidence)))
    if status != "valid":
        confidence *= penalty

    return FeatureResult(
        feature_id=feature.feature_id,
        module=infer_module_name(feature.feature_id, feature.module, config),
        raw_value=float(raw_value),
        normalized_value=value,
        confidence=confidence,
        metadata=metadata,
        status=status,
    )


def build_evidence(feature: FeatureResult, config: RuleConfig) -> EvidenceItem:
    """Build a deterministic evidence item from one normalized feature."""
    sanitized = sanitize_feature(feature, config)
    direction = config.feature_directions.get(
        sanitized.feature_id,
        config.feature_directions.get("default", "higher_is_screen"),
    )
    contribution = sanitized.normalized_value
    if direction == "lower_is_screen":
        contribution = 1.0 - contribution

    label = classify_evidence(contribution, config)
    weight = feature_weight(sanitized.feature_id, config)
    strength = abs(contribution - 0.5) * weight * sanitized.confidence
    return EvidenceItem(
        feature_id=sanitized.feature_id,
        module=sanitized.module,
        value=sanitized.normalized_value,
        contribution=contribution,
        weight=weight,
        confidence=sanitized.confidence,
        label=label,
        direction=direction,
        metadata={**sanitized.metadata, "strength": strength},
    )


def split_evidence(
    evidence_items: list[EvidenceItem],
) -> tuple[list[EvidenceItem], list[EvidenceItem]]:
    """Split evidence into screen-supporting and real-supporting lists."""
    supporting = [item for item in evidence_items if is_screen_evidence(item.label)]
    opposing = [item for item in evidence_items if is_real_evidence(item.label)]

    def strength(item: EvidenceItem) -> float:
        return float(item.metadata["strength"])

    return sorted(supporting, key=strength, reverse=True), sorted(
        opposing,
        key=strength,
        reverse=True,
    )
