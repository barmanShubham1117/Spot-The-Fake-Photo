from __future__ import annotations

from src.engine.feature_engine import FeatureResult


def normalize_feature(feature: FeatureResult) -> FeatureResult:
    return FeatureResult(
        feature_id=feature.feature_id,
        module=feature.module,
        raw_value=feature.raw_value,
        normalized_value=float(max(0.0, min(1.0, feature.normalized_value))),
        confidence=feature.confidence,
        metadata=feature.metadata,
        status=feature.status,
    )
