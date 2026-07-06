from __future__ import annotations

from typing import Any, Dict

from src.engine.feature_engine import UnifiedFeatureVector


def serialize_features(vector: UnifiedFeatureVector) -> Dict[str, Any]:
    return {
        "registry_version": vector.registry_version,
        "feature_count": vector.feature_count,
        "metadata": vector.metadata,
        "extraction_time_ms": vector.extraction_time_ms,
        "features": [
            {
                "feature_id": feature.feature_id,
                "module": feature.module,
                "raw_value": feature.raw_value,
                "normalized_value": feature.normalized_value,
                "confidence": feature.confidence,
                "metadata": feature.metadata,
                "status": feature.status,
            }
            for feature in vector.features
        ],
    }
