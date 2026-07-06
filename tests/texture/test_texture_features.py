from __future__ import annotations

import numpy as np

from src.features.registry import FeatureRegistry
from src.features.texture import register_texture_features
from src.features.texture.entropy import compute_entropy
from src.features.texture.extractor import compute_texture_summary, extract_texture_features
from src.features.texture.glcm import compute_glcm
from src.features.texture.lbp import compute_lbp
from src.features.texture.normalize import normalize_texture_value
from src.features.texture.statistics import compute_local_variance, compute_texture_uniformity
from src.preprocessing.pipeline import ProcessedImage
from src.preprocessing.metadata import ImageMetadata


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


def test_compute_lbp_returns_array() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    lbp = compute_lbp(gray)

    assert lbp.shape == gray.shape
    assert np.isfinite(lbp).all()


def test_compute_glcm_returns_statistics() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    metrics = compute_glcm(gray)

    assert set(metrics) == {"contrast", "correlation", "homogeneity", "energy", "dissimilarity"}
    assert all(isinstance(value, float) for value in metrics.values())


def test_compute_entropy_returns_float() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    value = compute_entropy(gray)

    assert isinstance(value, float)


def test_local_variance_and_uniformity_are_finite() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    variance = compute_local_variance(gray)
    uniformity = compute_texture_uniformity(gray)

    assert np.isfinite(variance)
    assert np.isfinite(uniformity)


def test_normalize_texture_value_clamps_to_unit_interval() -> None:
    assert normalize_texture_value(-1.0) == 0.0
    assert normalize_texture_value(2.0) == 1.0
    assert 0.0 <= normalize_texture_value(0.5) <= 1.0


def test_extract_texture_features_returns_normalized_vector() -> None:
    processed = make_processed_image()
    vector = extract_texture_features(processed)

    assert len(vector.features) == 12
    assert all(0.0 <= feature.normalized_value <= 1.0 for feature in vector.features)
    assert vector.features[0].feature_id.startswith("LBP")
    assert vector.features[-1].feature_id.startswith("TEX")


def test_compute_texture_summary_returns_expected_keys() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    summary = compute_texture_summary(gray)

    assert set(summary) == {
        "uniform_pattern_ratio",
        "lbp_entropy",
        "dominant_pattern_strength",
        "glcm_contrast",
        "glcm_correlation",
        "glcm_homogeneity",
        "glcm_energy",
        "glcm_dissimilarity",
        "global_entropy",
        "local_entropy_mean",
        "local_variance",
        "texture_uniformity",
    }


def test_registry_integration() -> None:
    registry = FeatureRegistry()
    register_texture_features(registry)

    assert registry.get_prefix("texture") == "LBP"
    assert registry.get_description("texture") == "Texture analysis"
