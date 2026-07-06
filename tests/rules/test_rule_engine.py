from __future__ import annotations

import tempfile
import time
from pathlib import Path

import cv2
import numpy as np

from src.engine.feature_engine import (
    FeatureResult,
    UnifiedFeatureVector,
    extract_features,
)
from src.preprocessing.pipeline import ProcessedImage, preprocess
from src.rules import RuleEngineResult, evaluate, generate_explanation, score_module
from src.rules.config import RuleConfig, load_rule_config
from src.rules.evaluator import evaluate_rule_score, score_modules
from src.rules.evidence import build_evidence
from src.rules.thresholds import classify_evidence


def make_feature(
    feature_id: str,
    value: float,
    module: str = "unknown",
    confidence: float = 1.0,
    status: str = "valid",
) -> FeatureResult:
    return FeatureResult(
        feature_id=feature_id,
        module=module,
        raw_value=value,
        normalized_value=value,
        confidence=confidence,
        metadata={"source": "test"},
        status=status,
    )


def make_vector(features: list[FeatureResult]) -> UnifiedFeatureVector:
    return UnifiedFeatureVector(
        features=features,
        registry_version="test",
        feature_count=len(features),
        metadata={"source": "test"},
        extraction_time_ms=0.0,
    )


def make_processed_image() -> ProcessedImage:
    image = np.zeros((64, 64, 3), dtype=np.uint8)
    image[16:48, 16:48, :] = 255
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as temp_file:
        temp_path = Path(temp_file.name)
    cv2.imwrite(str(temp_path), image)
    processed = preprocess(temp_path)
    temp_path.unlink()
    return processed


def test_load_rule_config_reads_external_files() -> None:
    config = load_rule_config()

    assert isinstance(config, RuleConfig)
    assert config.module_weights["frequency"] == 0.22
    assert config.module_prefixes["spatial"] == ("EDGE", "BLUR")
    assert config.evidence_thresholds["neutral_max"] == 0.6


def test_threshold_classification_uses_configured_bands() -> None:
    config = load_rule_config()

    assert classify_evidence(0.1, config) == "strong_real"
    assert classify_evidence(0.3, config) == "weak_real"
    assert classify_evidence(0.5, config) == "neutral"
    assert classify_evidence(0.7, config) == "weak_screen"
    assert classify_evidence(0.9, config) == "strong_screen"


def test_build_evidence_infers_module_and_direction() -> None:
    config = load_rule_config()
    evidence = build_evidence(
        make_feature("JPEG_001", 0.9, module="forensics"),
        config,
    )
    inverted = build_evidence(
        make_feature("PHOTO_001", 0.2, module="forensics"),
        config,
    )

    assert evidence.module == "jpeg"
    assert evidence.label == "strong_screen"
    assert inverted.module == "photometric"
    assert inverted.direction == "lower_is_screen"
    assert inverted.contribution == 0.8


def test_score_module_uses_weighted_normalized_features() -> None:
    config = load_rule_config()
    features = [
        make_feature("FFT_001", 0.8),
        make_feature("FFT_002", 0.6),
        make_feature("JPEG_001", 0.2, module="forensics"),
    ]

    score = score_module("frequency", features, config)

    assert 0.69 <= score <= 0.71


def test_missing_module_uses_configured_default() -> None:
    config = load_rule_config()
    scores = score_modules([], config)

    assert scores["frequency"] == config.defaults["missing_module_score"]
    assert scores["reflection"] == config.defaults["missing_module_score"]


def test_evaluate_returns_deterministic_rule_result() -> None:
    vector = make_vector(
        [
            make_feature("FFT_001", 0.9),
            make_feature("MOIRE_001", 0.85),
            make_feature("EDGE_001", 0.7),
            make_feature("BLUR_001", 0.65),
            make_feature("JPEG_001", 0.8, module="forensics"),
            make_feature("PHOTO_001", 0.2, module="forensics"),
            make_feature("REFLECT_001", 0.75, module="forensics"),
        ]
    )

    first = evaluate(vector)
    second = evaluate(vector)

    assert isinstance(first, RuleEngineResult)
    assert first.rule_score == second.rule_score
    assert first.module_scores == second.module_scores
    assert 0.0 <= first.rule_score <= 1.0
    assert first.explanation["prediction"] == "screen"


def test_invalid_feature_defaults_and_reduces_confidence() -> None:
    config = load_rule_config()
    feature = make_feature("FFT_001", float("nan"), status="invalid")
    evidence = build_evidence(feature, config)

    assert evidence.value == config.defaults["feature_value"]
    assert evidence.confidence < 1.0
    assert evidence.metadata["rule_validation"] == "invalid_value"


def test_generate_explanation_contains_required_sections() -> None:
    vector = make_vector(
        [
            make_feature("FFT_001", 0.9),
            make_feature("JPEG_001", 0.1, module="forensics"),
        ]
    )
    result = evaluate(vector)
    explanation = generate_explanation(result)

    assert set(explanation) == {
        "prediction",
        "top_modules",
        "top_positive_features",
        "top_negative_features",
        "triggered_thresholds",
        "evidence_summary",
    }
    assert isinstance(explanation["top_modules"], list)


def test_evaluate_rule_score_returns_module_scores() -> None:
    config = load_rule_config()
    score, module_scores, evidence_items = evaluate_rule_score(
        [make_feature("MOIRE_001", 1.0)],
        config,
    )

    assert 0.0 <= score <= 1.0
    assert "moire" in module_scores
    assert len(evidence_items) == 1


def test_unified_feature_engine_integration() -> None:
    processed = make_processed_image()
    vector = extract_features(processed)
    result = evaluate(vector)

    assert result.metadata["feature_count"] == vector.feature_count
    assert set(result.module_scores) == {
        "frequency",
        "moire",
        "texture",
        "spatial",
        "jpeg",
        "photometric",
        "reflection",
    }


def test_rule_engine_latency_smoke_check() -> None:
    vector = make_vector([make_feature("FFT_001", 0.8) for _ in range(80)])
    evaluate(vector)

    start = time.perf_counter()
    for _ in range(50):
        evaluate(vector)
    elapsed_ms = (time.perf_counter() - start) * 1000.0 / 50.0

    assert elapsed_ms < 3.0
