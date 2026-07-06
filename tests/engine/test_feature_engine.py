from __future__ import annotations

import tempfile
from pathlib import Path

import cv2
import numpy as np

from src.engine.feature_engine import extract_features, serialize_features, UnifiedFeatureVector
from src.preprocessing.pipeline import preprocess


def make_preprocessed_image() -> "ProcessedImage":
    image = np.zeros((64, 64, 3), dtype=np.uint8)
    image[16:48, 16:48, :] = 255

    with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as temp_file:
        temp_path = Path(temp_file.name)
    cv2.imwrite(str(temp_path), image)
    processed = preprocess(temp_path)
    temp_path.unlink()
    return processed


def test_extract_features_returns_unified_vector() -> None:
    processed = make_preprocessed_image()
    vector = extract_features(processed)

    assert isinstance(vector, UnifiedFeatureVector)
    assert vector.feature_count == len(vector.features)
    assert vector.feature_count > 0
    assert vector.registry_version == "1.0"
    assert all(0.0 <= feature.normalized_value <= 1.0 for feature in vector.features)


def test_serialize_features_returns_dict() -> None:
    processed = make_preprocessed_image()
    vector = extract_features(processed)
    payload = serialize_features(vector)

    assert payload["registry_version"] == "1.0"
    assert payload["feature_count"] == vector.feature_count
    assert isinstance(payload["features"], list)
    assert len(payload["features"]) == vector.feature_count
