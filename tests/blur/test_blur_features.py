from __future__ import annotations

import cv2
import numpy as np

from src.features.blur import register_blur_features
from src.features.blur.brenner import compute_brenner_gradient
from src.features.blur.extractor import estimate_blur, extract_blur_features
from src.features.blur.focus import (
    compute_blur_consistency,
    compute_local_focus_variance,
    compute_multiscale_sharpness,
    compute_sharp_region_ratio,
    estimate_edge_width,
)
from src.features.blur.laplacian import compute_laplacian_variance
from src.features.blur.normalize import normalize_blur_value
from src.features.blur.tenengrad import compute_tenengrad
from src.features.blur.visualize import build_blur_visualizations
from src.features.registry import FeatureRegistry
from src.preprocessing.metadata import ImageMetadata
from src.preprocessing.pipeline import ProcessedImage


def make_processed_image(gray: np.ndarray | None = None) -> ProcessedImage:
    if gray is None:
        gray = np.zeros((64, 64), dtype=np.uint8)
        gray[16:48, 16:48] = 255
    image = np.repeat(gray[:, :, None], 3, axis=2)
    metadata = ImageMetadata(
        width=gray.shape[1],
        height=gray.shape[0],
        channels=3,
        bit_depth=8,
        file_size=1000,
        image_format="png",
    )
    return ProcessedImage(
        original_image=image,
        rgb_image=image,
        grayscale_image=gray,
        normalized_image=image.astype(np.float32) / 255.0,
        metadata=metadata,
    )


def test_laplacian_tenengrad_and_brenner_detect_edges() -> None:
    smooth = np.full((64, 64), 128, dtype=np.uint8)
    edged = smooth.copy()
    edged[:, 32:] = 255

    assert compute_laplacian_variance(edged) > compute_laplacian_variance(smooth)
    assert compute_tenengrad(edged) > compute_tenengrad(smooth)
    assert compute_brenner_gradient(edged) > compute_brenner_gradient(smooth)


def test_focus_metrics_return_finite_values() -> None:
    gray = make_processed_image().grayscale_image

    values = [
        compute_local_focus_variance(gray),
        compute_sharp_region_ratio(gray),
        compute_blur_consistency(gray),
        estimate_edge_width(gray),
        compute_multiscale_sharpness(gray),
    ]

    assert all(np.isfinite(value) for value in values)


def test_blur_reduces_sharpness_metrics() -> None:
    sharp = make_processed_image().grayscale_image
    blurred = cv2.GaussianBlur(sharp, (9, 9), 0)

    assert compute_laplacian_variance(sharp) > compute_laplacian_variance(blurred)
    assert compute_tenengrad(sharp) > compute_tenengrad(blurred)
    assert compute_multiscale_sharpness(sharp) > compute_multiscale_sharpness(blurred)


def test_normalize_blur_value_clamps_to_unit_interval() -> None:
    assert normalize_blur_value("BLUR_001", -1.0) == 0.0
    assert normalize_blur_value("BLUR_001", 1_000_000.0) == 1.0
    assert 0.0 <= normalize_blur_value("BLUR_005", 0.5) <= 1.0


def test_estimate_blur_returns_expected_keys() -> None:
    summary = estimate_blur(make_processed_image().grayscale_image)

    assert set(summary) == {
        "variance_of_laplacian",
        "tenengrad_sharpness",
        "brenner_gradient",
        "local_focus_variance",
        "sharp_region_ratio",
        "blur_consistency",
        "edge_width_estimate",
        "multiscale_sharpness",
    }


def test_extract_blur_features_returns_ordered_normalized_vector() -> None:
    vector = extract_blur_features(make_processed_image())

    assert [feature.feature_id for feature in vector.features] == [
        "BLUR_001",
        "BLUR_002",
        "BLUR_003",
        "BLUR_004",
        "BLUR_005",
        "BLUR_006",
        "BLUR_007",
        "BLUR_008",
    ]
    assert all(0.0 <= feature.normalized_value <= 1.0 for feature in vector.features)


def test_blur_extraction_is_deterministic() -> None:
    processed = make_processed_image()

    assert extract_blur_features(processed) == extract_blur_features(processed)


def test_blur_visualizations_return_debug_maps() -> None:
    gray = make_processed_image().grayscale_image
    maps = build_blur_visualizations(gray)

    assert set(maps) == {
        "laplacian_response",
        "gradient_magnitude",
        "local_sharpness",
        "blur_consistency",
        "sharp_region_mask",
    }
    assert all(value.shape == gray.shape for value in maps.values())


def test_blur_registry_integration() -> None:
    registry = FeatureRegistry()
    register_blur_features(registry)

    assert registry.get_prefix("blur") == "BLUR"
    assert registry.get_description("blur") == "Blur and focus analysis"
