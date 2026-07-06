from __future__ import annotations

import numpy as np

from src.features.photometric.extractor import extract_photometric_features
from src.features.photometric.normalize import normalize_photometric_value
from src.features.registry import FeatureRegistry
from src.features.photometric import register_photometric_features
from src.preprocessing.metadata import ImageMetadata
from src.preprocessing.pipeline import ProcessedImage


def make_processed_image() -> ProcessedImage:
    image = np.zeros((64, 64, 3), dtype=np.uint8)
    image[16:48, 16:48, :] = 255
    metadata = ImageMetadata(width=64, height=64, channels=3, bit_depth=8, file_size=1000, image_format="png")
    return ProcessedImage(
        original_image=image,
        rgb_image=image,
        grayscale_image=np.mean(image, axis=2).astype(np.uint8),
        normalized_image=image.astype(np.float32) / 255.0,
        metadata=metadata,
    )


def test_extract_photometric_features_returns_normalized_vector() -> None:
    processed = make_processed_image()
    vector = extract_photometric_features(processed)

    assert len(vector.features) == 10
    assert all(0.0 <= feature.normalized_value <= 1.0 for feature in vector.features)
    assert vector.features[0].feature_id.startswith("PHOTO")


def test_normalize_photometric_value_clamps_to_unit_interval() -> None:
    assert normalize_photometric_value(-1.0) == 0.0
    assert normalize_photometric_value(2.0) == 1.0
    assert 0.0 <= normalize_photometric_value(0.5) <= 1.0


def test_registry_integration() -> None:
    registry = FeatureRegistry()
    register_photometric_features(registry)

    assert registry.get_prefix("photometric") == "PHOTO"
    assert registry.get_description("photometric") == "Photometric analysis"
