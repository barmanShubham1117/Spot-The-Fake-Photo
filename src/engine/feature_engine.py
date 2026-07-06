from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Dict, List

from src.features.edge.extractor import extract_edge_features
from src.features.frequency.extractor import extract_frequency_features
from src.features.jpeg.extractor import extract_jpeg_features
from src.features.moire.extractor import extract_moire_features
from src.features.photometric.extractor import extract_photometric_features
from src.features.reflection.extractor import extract_reflection_features
from src.features.spatial import extract_spatial_features
from src.features.texture.extractor import extract_texture_features
from src.features.forensics import extract_forensics_features
from src.preprocessing.pipeline import ProcessedImage
from src.utils.config import load_config


@dataclass(frozen=True)
class FeatureResult:
    feature_id: str
    module: str
    raw_value: float
    normalized_value: float
    confidence: float
    metadata: Dict[str, Any]
    status: str = "valid"


@dataclass(frozen=True)
class UnifiedFeatureVector:
    features: List[FeatureResult]
    registry_version: str
    feature_count: int
    metadata: Dict[str, Any]
    extraction_time_ms: float


def validate_feature(feature: FeatureResult) -> FeatureResult:
    if not isinstance(feature.raw_value, (int, float)) or not isinstance(feature.normalized_value, (int, float)):
        return FeatureResult(
            feature_id=feature.feature_id,
            module=feature.module,
            raw_value=0.0,
            normalized_value=0.0,
            confidence=feature.confidence,
            metadata={**feature.metadata, "validation": "type_error"},
            status="invalid",
        )
    if not (feature.normalized_value >= 0.0 and feature.normalized_value <= 1.0):
        return FeatureResult(
            feature_id=feature.feature_id,
            module=feature.module,
            raw_value=feature.raw_value,
            normalized_value=float(max(0.0, min(1.0, feature.normalized_value))),
            confidence=feature.confidence,
            metadata={**feature.metadata, "validation": "clamped"},
            status="clamped",
        )
    return feature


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


def build_feature_results(image: ProcessedImage) -> List[FeatureResult]:
    results: List[FeatureResult] = []

    frequency = extract_frequency_features(image)
    results.extend(
        FeatureResult(
            feature_id=feature.feature_id,
            module="frequency",
            raw_value=feature.raw_value,
            normalized_value=feature.normalized_value,
            confidence=feature.confidence,
            metadata=feature.metadata,
        )
        for feature in frequency.features
    )

    moire = extract_moire_features(image)
    results.extend(
        FeatureResult(
            feature_id=feature.feature_id,
            module="moire",
            raw_value=feature.raw_value,
            normalized_value=feature.normalized_value,
            confidence=feature.confidence,
            metadata=feature.metadata,
        )
        for feature in moire.features
    )

    texture = extract_texture_features(image)
    results.extend(
        FeatureResult(
            feature_id=feature.feature_id,
            module="texture",
            raw_value=feature.raw_value,
            normalized_value=feature.normalized_value,
            confidence=feature.confidence,
            metadata=feature.metadata,
        )
        for feature in texture.features
    )

    spatial = extract_spatial_features(image)
    results.extend(
        FeatureResult(
            feature_id=feature.feature_id,
            module="spatial",
            raw_value=feature.raw_value,
            normalized_value=feature.normalized_value,
            confidence=feature.confidence,
            metadata=feature.metadata,
        )
        for feature in spatial.features
    )

    forensics = extract_forensics_features(image)
    results.extend(
        FeatureResult(
            feature_id=feature.feature_id,
            module="forensics",
            raw_value=feature.raw_value,
            normalized_value=feature.normalized_value,
            confidence=feature.confidence,
            metadata=feature.metadata,
        )
        for feature in forensics.features
    )

    return results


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


def extract_features(image: ProcessedImage) -> UnifiedFeatureVector:
    start = time.perf_counter()
    config = load_config()
    feature_results = build_feature_results(image)
    validated = [validate_feature(feature) for feature in feature_results]
    normalized = [normalize_feature(feature) for feature in validated]
    duration_ms = (time.perf_counter() - start) * 1000.0

    return UnifiedFeatureVector(
        features=normalized,
        registry_version=str(config.get("feature_registry", {}).get("version", "1.0")),
        feature_count=len(normalized),
        metadata={"source": "unified_engine"},
        extraction_time_ms=duration_ms,
    )
