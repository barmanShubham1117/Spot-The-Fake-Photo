from __future__ import annotations

import numpy as np

from src.features.blur.brenner import compute_brenner_gradient
from src.features.blur.feature_vector import BlurFeature, BlurFeatureVector
from src.features.blur.focus import (
    compute_blur_consistency_from_map,
    compute_local_focus_variance_from_map,
    compute_local_sharpness_map_from_laplacian,
    compute_multiscale_sharpness_from_base,
    compute_sharp_region_ratio_from_map,
    estimate_edge_width_from_maps,
)
from src.features.blur.laplacian import compute_laplacian_variance_from_response
from src.features.blur.normalize import normalize_blur_value
from src.features.blur.tenengrad import compute_tenengrad_from_magnitude
from src.features.edge.canny import compute_canny_edges
from src.features.edge.gradients import compute_gradients, validate_grayscale
from src.features.edge.laplacian import compute_laplacian_response
from src.preprocessing.pipeline import ProcessedImage

BLUR_DEFINITIONS = (
    ("BLUR_001", "variance_of_laplacian", "laplacian_variance"),
    ("BLUR_002", "tenengrad_sharpness", "sobel_energy"),
    ("BLUR_003", "brenner_gradient", "two_pixel_difference"),
    ("BLUR_004", "local_focus_variance", "tile_laplacian_variance"),
    ("BLUR_005", "sharp_region_ratio", "local_sharpness_threshold"),
    ("BLUR_006", "blur_consistency", "local_focus_uniformity"),
    ("BLUR_007", "edge_width_estimate", "edge_transition_width"),
    ("BLUR_008", "multiscale_sharpness", "pyramid_laplacian_variance"),
)


def estimate_blur(gray: np.ndarray) -> dict[str, float]:
    """Return raw blur and focus metrics for a grayscale image."""
    image = validate_grayscale(gray)
    gradients = compute_gradients(image)
    magnitude = gradients["magnitude"]
    edges = compute_canny_edges(image)
    laplacian = compute_laplacian_response(image)
    laplacian_variance = compute_laplacian_variance_from_response(laplacian)
    return estimate_blur_from_maps(
        image,
        magnitude,
        edges,
        laplacian,
        laplacian_variance,
    )


def estimate_blur_from_maps(
    gray: np.ndarray,
    magnitude: np.ndarray,
    edges: np.ndarray,
    laplacian: np.ndarray,
    laplacian_variance: float,
) -> dict[str, float]:
    """Return raw blur metrics from shared spatial response maps."""
    image = validate_grayscale(gray)
    local_sharpness_map = compute_local_sharpness_map_from_laplacian(laplacian)
    return {
        "variance_of_laplacian": laplacian_variance,
        "tenengrad_sharpness": compute_tenengrad_from_magnitude(magnitude),
        "brenner_gradient": compute_brenner_gradient(image),
        "local_focus_variance": compute_local_focus_variance_from_map(
            local_sharpness_map
        ),
        "sharp_region_ratio": compute_sharp_region_ratio_from_map(local_sharpness_map),
        "blur_consistency": compute_blur_consistency_from_map(local_sharpness_map),
        "edge_width_estimate": estimate_edge_width_from_maps(edges, magnitude),
        "multiscale_sharpness": compute_multiscale_sharpness_from_base(
            image,
            laplacian_variance,
        ),
    }


def build_blur_feature_vector(summary: dict[str, float]) -> BlurFeatureVector:
    """Build the ordered blur feature vector from raw summary values."""
    features = tuple(
        BlurFeature(
            feature_id,
            summary[key],
            normalize_blur_value(feature_id, summary[key]),
            0.75,
            {"source": source},
        )
        for feature_id, key, source in BLUR_DEFINITIONS
    )
    return BlurFeatureVector(features=features)


def extract_blur_features(image: ProcessedImage) -> BlurFeatureVector:
    """Extract eight deterministic blur and focus features."""
    gray = np.asarray(image.grayscale_image, dtype=np.uint8)
    return build_blur_feature_vector(estimate_blur(gray))
