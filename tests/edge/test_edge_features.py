from __future__ import annotations

import numpy as np

from src.features.edge import register_edge_features
from src.features.edge.canny import compute_canny_edges, compute_edge_density
from src.features.edge.connectivity import compute_edge_connectivity
from src.features.edge.extractor import compute_edge_summary, extract_edge_features
from src.features.edge.gradients import compute_gradients
from src.features.edge.laplacian import compute_laplacian_sharpness
from src.features.edge.normalize import normalize_edge_value
from src.features.edge.visualize import build_edge_visualizations
from src.features.registry import FeatureRegistry
from src.features.spatial import extract_spatial_features
from src.preprocessing.metadata import ImageMetadata
from src.preprocessing.pipeline import ProcessedImage


def make_processed_image() -> ProcessedImage:
    image = np.zeros((64, 64, 3), dtype=np.uint8)
    image[16:48, 16:48, :] = 255
    metadata = ImageMetadata(
        width=64,
        height=64,
        channels=3,
        bit_depth=8,
        file_size=1000,
        image_format="png",
    )
    return ProcessedImage(
        original_image=image,
        rgb_image=image,
        grayscale_image=np.mean(image, axis=2).astype(np.uint8),
        normalized_image=image.astype(np.float32) / 255.0,
        metadata=metadata,
    )


def test_compute_gradients_returns_expected_arrays() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    gray[:, 16:] = 255
    gradients = compute_gradients(gray)

    assert set(gradients) == {
        "gradient_x",
        "gradient_y",
        "magnitude",
        "orientation",
    }
    assert gradients["magnitude"].shape == gray.shape
    assert np.isfinite(gradients["orientation"]).all()


def test_canny_edges_and_density_are_finite() -> None:
    gray = np.zeros((32, 32), dtype=np.uint8)
    gray[8:24, 8:24] = 255
    edges = compute_canny_edges(gray)

    assert edges.shape == gray.shape
    assert 0.0 <= compute_edge_density(edges) <= 1.0


def test_connectivity_returns_expected_keys() -> None:
    edges = np.zeros((32, 32), dtype=np.uint8)
    edges[4:28, 16] = 1
    metrics = compute_edge_connectivity(edges, long_edge_threshold=8)

    assert set(metrics) == {
        "edge_continuity_score",
        "long_edge_ratio",
        "edge_fragmentation",
    }
    assert all(np.isfinite(value) for value in metrics.values())


def test_laplacian_sharpness_increases_for_step_edge() -> None:
    smooth = np.full((32, 32), 128, dtype=np.uint8)
    edged = smooth.copy()
    edged[:, 16:] = 255

    assert compute_laplacian_sharpness(edged) > compute_laplacian_sharpness(smooth)


def test_normalize_edge_value_clamps_to_unit_interval() -> None:
    assert normalize_edge_value("EDGE_001", -1.0) == 0.0
    assert normalize_edge_value("EDGE_001", 100.0) == 1.0
    assert 0.0 <= normalize_edge_value("EDGE_009", 50.0) <= 1.0


def test_extract_edge_features_returns_ordered_normalized_vector() -> None:
    processed = make_processed_image()
    vector = extract_edge_features(processed)

    assert [feature.feature_id for feature in vector.features] == [
        "EDGE_001",
        "EDGE_002",
        "EDGE_003",
        "EDGE_004",
        "EDGE_005",
        "EDGE_006",
        "EDGE_007",
        "EDGE_008",
        "EDGE_009",
        "EDGE_010",
    ]
    assert all(0.0 <= feature.normalized_value <= 1.0 for feature in vector.features)


def test_edge_summary_is_deterministic() -> None:
    gray = make_processed_image().grayscale_image

    assert compute_edge_summary(gray) == compute_edge_summary(gray)


def test_edge_visualizations_return_debug_maps() -> None:
    gray = make_processed_image().grayscale_image
    maps = build_edge_visualizations(gray)

    assert set(maps) == {
        "gradient_magnitude",
        "gradient_orientation",
        "canny_edges",
        "connected_edges",
        "laplacian_response",
    }
    assert all(value.shape == gray.shape for value in maps.values())


def test_edge_registry_integration() -> None:
    registry = FeatureRegistry()
    register_edge_features(registry)

    assert registry.get_prefix("edge") == "EDGE"
    assert registry.get_description("edge") == "Edge and gradient analysis"


def test_spatial_vector_starts_with_edge_and_appends_blur() -> None:
    vector = extract_spatial_features(make_processed_image())

    assert len(vector.features) == 18
    assert vector.features[0].feature_id == "EDGE_001"
    assert vector.features[9].feature_id == "EDGE_010"
    assert vector.features[10].feature_id == "BLUR_001"
