from __future__ import annotations

import cv2
import numpy as np

from src.features.blur.laplacian import compute_laplacian_variance
from src.features.edge.canny import compute_canny_edges
from src.features.edge.gradients import compute_gradients, validate_grayscale
from src.features.edge.laplacian import compute_laplacian_response


def compute_local_sharpness_map(gray: np.ndarray, tile_size: int = 16) -> np.ndarray:
    """Return a tile-level Laplacian-variance map expanded to image size."""
    image = validate_grayscale(gray)
    return compute_local_sharpness_map_from_laplacian(
        compute_laplacian_response(image),
        tile_size,
    )


def compute_local_sharpness_map_from_laplacian(
    laplacian: np.ndarray,
    tile_size: int = 16,
) -> np.ndarray:
    """Return a tile-level sharpness map from a precomputed Laplacian."""
    laplacian = validate_grayscale(laplacian)
    height, width = laplacian.shape
    padded_height = int(np.ceil(height / tile_size) * tile_size)
    padded_width = int(np.ceil(width / tile_size) * tile_size)
    padded = cv2.copyMakeBorder(
        laplacian,
        0,
        padded_height - height,
        0,
        padded_width - width,
        cv2.BORDER_REFLECT_101,
    )
    tiles = padded.reshape(
        padded_height // tile_size,
        tile_size,
        padded_width // tile_size,
        tile_size,
    )
    tile_variances = np.var(tiles, axis=(1, 3)).astype(np.float32)
    sharpness_map = np.repeat(
        np.repeat(tile_variances, tile_size, axis=0),
        tile_size,
        axis=1,
    )
    return sharpness_map[:height, :width]


def compute_local_focus_variance_from_map(sharpness_map: np.ndarray) -> float:
    """Return variance across a precomputed local focus map."""
    return float(np.var(sharpness_map))


def compute_local_focus_variance(gray: np.ndarray) -> float:
    """Return variance across local focus estimates."""
    return compute_local_focus_variance_from_map(compute_local_sharpness_map(gray))


def compute_sharp_region_ratio_from_map(sharpness_map: np.ndarray) -> float:
    """Return the fraction of pixels in locally sharp regions from a map."""
    if sharpness_map.size == 0:
        return 0.0
    threshold = max(float(np.median(sharpness_map)), 1.0)
    return float(np.count_nonzero(sharpness_map >= threshold) / sharpness_map.size)


def compute_sharp_region_ratio(gray: np.ndarray) -> float:
    """Return the fraction of pixels in locally sharp regions."""
    return compute_sharp_region_ratio_from_map(compute_local_sharpness_map(gray))


def compute_blur_consistency_from_map(sharpness_map: np.ndarray) -> float:
    """Return a high score when local blur is spatially uniform from a map."""
    mean = float(np.mean(sharpness_map))
    if mean == 0.0:
        return 1.0
    coefficient = float(np.std(sharpness_map) / (mean + 1e-6))
    return float(1.0 / (1.0 + coefficient))


def compute_blur_consistency(gray: np.ndarray) -> float:
    """Return a high score when local blur is spatially uniform."""
    return compute_blur_consistency_from_map(compute_local_sharpness_map(gray))


def estimate_edge_width_from_maps(edges: np.ndarray, magnitude: np.ndarray) -> float:
    """Estimate transition width from precomputed edges and gradients."""
    edges = (np.asarray(edges) > 0).astype(np.uint8)
    magnitude = np.asarray(magnitude, dtype=np.float32)
    if np.count_nonzero(edges) == 0:
        return 0.0

    strong_threshold = float(np.percentile(magnitude, 90.0))
    strong_edges = np.logical_and(edges > 0, magnitude >= strong_threshold)
    if np.count_nonzero(strong_edges) == 0:
        strong_edges = edges > 0

    kernel = np.ones((5, 5), dtype=np.uint8)
    edge_band_mask = cv2.dilate(edges, kernel, iterations=1) > 0
    edge_band = np.logical_and(edge_band_mask, magnitude > 0.0)
    if np.count_nonzero(edge_band) == 0:
        return 1.0
    transition_width = float(
        np.count_nonzero(edge_band) / np.count_nonzero(strong_edges)
    )
    return transition_width


def estimate_edge_width(gray: np.ndarray) -> float:
    """Estimate transition width around strong edges."""
    image = validate_grayscale(gray)
    edges = compute_canny_edges(image)
    magnitude = compute_gradients(image)["magnitude"]
    return estimate_edge_width_from_maps(edges, magnitude)


def compute_multiscale_sharpness_from_base(
    gray: np.ndarray,
    base_sharpness: float,
) -> float:
    """Aggregate Laplacian variance across a pyramid using a base value."""
    image = np.clip(validate_grayscale(gray), 0, 255).astype(np.uint8)
    weights = (0.5, 0.3, 0.2)
    values: list[float] = [base_sharpness]
    current = image
    for _ in weights[1:]:
        if min(current.shape) < 16:
            current = current.copy()
        else:
            current = cv2.pyrDown(current)
        values.append(compute_laplacian_variance(current))
    return float(np.average(values, weights=weights[: len(values)]))


def compute_multiscale_sharpness(gray: np.ndarray) -> float:
    """Aggregate Laplacian variance across a small Gaussian pyramid."""
    base_sharpness = compute_laplacian_variance(gray)
    return compute_multiscale_sharpness_from_base(gray, base_sharpness)
