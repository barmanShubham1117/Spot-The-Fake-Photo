from __future__ import annotations

from typing import Any

from src.engine.feature_engine import FeatureResult


def validate_feature(feature: FeatureResult) -> FeatureResult:
    if not isinstance(feature.raw_value, (int, float)):
        return feature.__class__(
            feature_id=feature.feature_id,
            module=feature.module,
            raw_value=0.0,
            normalized_value=0.0,
            confidence=feature.confidence,
            metadata={**feature.metadata, "validation": "raw_type_error"},
            status="invalid",
        )

    normalized_value = feature.normalized_value
    if not isinstance(normalized_value, (int, float)) or not isinstance(normalized_value, bool):
        return feature.__class__(
            feature_id=feature.feature_id,
            module=feature.module,
            raw_value=feature.raw_value,
            normalized_value=0.0,
            confidence=feature.confidence,
            metadata={**feature.metadata, "validation": "normalized_type_error"},
            status="invalid",
        )

    if not (0.0 <= float(normalized_value) <= 1.0):
        return feature.__class__(
            feature_id=feature.feature_id,
            module=feature.module,
            raw_value=feature.raw_value,
            normalized_value=float(max(0.0, min(1.0, float(normalized_value)))),
            confidence=feature.confidence,
            metadata={**feature.metadata, "validation": "clamped"},
            status="clamped",
        )

    return feature
