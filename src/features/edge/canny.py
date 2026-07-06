from __future__ import annotations

import cv2
import numpy as np

from src.features.edge.gradients import validate_grayscale


def compute_canny_edges(
    gray: np.ndarray,
    low_threshold: int = 50,
    high_threshold: int = 150,
) -> np.ndarray:
    """Return a binary Canny edge map for a grayscale image."""
    image = np.clip(validate_grayscale(gray), 0, 255).astype(np.uint8)
    edges = cv2.Canny(image, low_threshold, high_threshold, L2gradient=True)
    return (edges > 0).astype(np.uint8)


def compute_edge_density(edges: np.ndarray) -> float:
    """Return the fraction of pixels marked as edges."""
    edge_map = np.asarray(edges)
    if edge_map.ndim != 2 or edge_map.size == 0:
        raise ValueError("Edge density requires a non-empty 2D edge map.")
    return float(np.count_nonzero(edge_map) / edge_map.size)
