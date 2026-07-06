from __future__ import annotations

import cv2
import numpy as np

from src.features.edge.canny import compute_canny_edges, compute_edge_density
from src.features.edge.connectivity import compute_edge_connectivity
from src.features.edge.feature_vector import EdgeFeature, EdgeFeatureVector
from src.features.edge.gradients import compute_gradients, validate_grayscale
from src.features.edge.laplacian import compute_laplacian_sharpness
from src.features.edge.normalize import normalize_edge_value
from src.preprocessing.pipeline import ProcessedImage

ORIENTATION_BINS = 18
MULTISCALE_WEIGHTS = (0.5, 0.3, 0.2)
EDGE_DEFINITIONS = (
    ("EDGE_001", "edge_density", "canny_edge_density"),
    ("EDGE_002", "mean_gradient_magnitude", "sobel_magnitude_mean"),
    ("EDGE_003", "gradient_magnitude_std", "sobel_magnitude_std"),
    ("EDGE_004", "gradient_orientation_entropy", "orientation_entropy"),
    ("EDGE_005", "dominant_orientation_ratio", "orientation_dominance"),
    ("EDGE_006", "edge_continuity_score", "connected_component_length"),
    ("EDGE_007", "long_edge_ratio", "long_connected_components"),
    ("EDGE_008", "edge_fragmentation", "component_fragmentation"),
    ("EDGE_009", "laplacian_sharpness", "laplacian_variance"),
    ("EDGE_010", "multiscale_edge_density", "pyramid_edge_density"),
)


def _stable_float(value: float) -> float:
    """Round tiny backend float variation out of public raw features."""
    return round(float(value), 5)


def _orientation_statistics(
    magnitude: np.ndarray,
    orientation: np.ndarray,
) -> tuple[float, float]:
    histogram, _ = np.histogram(
        orientation,
        bins=ORIENTATION_BINS,
        range=(0.0, 180.0),
        weights=magnitude,
    )
    total = float(np.sum(histogram))
    if total == 0.0:
        return 0.0, 0.0

    probabilities = histogram / total
    positive = probabilities[probabilities > 0.0]
    entropy = _stable_float(
        float(-np.sum(positive * np.log2(positive)) / np.log2(ORIENTATION_BINS))
    )
    dominant_ratio = _stable_float(float(np.max(histogram) / total))
    return entropy, dominant_ratio


def _compute_multiscale_edge_density(
    gray: np.ndarray,
    base_density: float | None = None,
) -> float:
    image = np.clip(validate_grayscale(gray), 0, 255).astype(np.uint8)
    densities: list[float] = []
    current = image
    for scale_index, _ in enumerate(MULTISCALE_WEIGHTS):
        if scale_index == 0 and base_density is not None:
            densities.append(base_density)
        else:
            densities.append(compute_edge_density(compute_canny_edges(current)))
        if min(current.shape) < 16:
            current = current.copy()
        else:
            current = cv2.pyrDown(current)
    return _stable_float(
        float(np.average(densities, weights=MULTISCALE_WEIGHTS[: len(densities)]))
    )


def compute_edge_summary(gray: np.ndarray) -> dict[str, float]:
    """Return raw edge and gradient statistics for a grayscale image."""
    image = validate_grayscale(gray)
    gradients = compute_gradients(image)
    edges = compute_canny_edges(image)
    laplacian_sharpness = compute_laplacian_sharpness(image)
    return compute_edge_summary_from_maps(image, gradients, edges, laplacian_sharpness)


def compute_edge_summary_from_maps(
    gray: np.ndarray,
    gradients: dict[str, np.ndarray],
    edges: np.ndarray,
    laplacian_sharpness: float,
) -> dict[str, float]:
    """Return edge statistics from shared spatial response maps."""
    image = validate_grayscale(gray)
    magnitude = gradients["magnitude"]
    orientation = gradients["orientation"]
    edge_density = compute_edge_density(edges)
    orientation_entropy, dominant_orientation_ratio = _orientation_statistics(
        magnitude,
        orientation,
    )
    connectivity = compute_edge_connectivity(edges)

    return {
        "edge_density": _stable_float(edge_density),
        "mean_gradient_magnitude": _stable_float(float(np.mean(magnitude))),
        "gradient_magnitude_std": _stable_float(float(np.std(magnitude))),
        "gradient_orientation_entropy": orientation_entropy,
        "dominant_orientation_ratio": dominant_orientation_ratio,
        "edge_continuity_score": _stable_float(connectivity["edge_continuity_score"]),
        "long_edge_ratio": _stable_float(connectivity["long_edge_ratio"]),
        "edge_fragmentation": _stable_float(connectivity["edge_fragmentation"]),
        "laplacian_sharpness": _stable_float(compute_laplacian_sharpness(image)),
        "multiscale_edge_density": _compute_multiscale_edge_density(
            image,
            edge_density,
        ),
    }


def build_edge_feature_vector(summary: dict[str, float]) -> EdgeFeatureVector:
    """Build the ordered edge feature vector from raw summary values."""
    features = tuple(
        EdgeFeature(
            feature_id,
            summary[key],
            normalize_edge_value(feature_id, summary[key]),
            0.75,
            {"source": source},
        )
        for feature_id, key, source in EDGE_DEFINITIONS
    )
    return EdgeFeatureVector(features=features)


def extract_edge_features(image: ProcessedImage) -> EdgeFeatureVector:
    """Extract ten deterministic edge and gradient features."""
    gray = np.asarray(image.grayscale_image, dtype=np.uint8)
    return build_edge_feature_vector(compute_edge_summary(gray))
