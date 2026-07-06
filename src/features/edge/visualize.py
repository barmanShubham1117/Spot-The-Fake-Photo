from __future__ import annotations

import cv2
import numpy as np

from src.features.edge.canny import compute_canny_edges
from src.features.edge.gradients import compute_gradients, validate_grayscale
from src.features.edge.laplacian import compute_laplacian_response


def _unit_map(values: np.ndarray) -> np.ndarray:
    value_range = float(np.ptp(values))
    if value_range == 0.0:
        return np.zeros_like(values, dtype=np.float32)
    return ((values - float(np.min(values))) / value_range).astype(np.float32)


def build_edge_visualizations(gray: np.ndarray) -> dict[str, np.ndarray]:
    """Build lightweight debug arrays for edge and gradient analysis."""
    image = validate_grayscale(gray)
    gradients = compute_gradients(image)
    edges = compute_canny_edges(image)
    _, labels = cv2.connectedComponents(edges, 8)
    return {
        "gradient_magnitude": _unit_map(gradients["magnitude"]),
        "gradient_orientation": gradients["orientation"] / 180.0,
        "canny_edges": edges.astype(np.uint8) * 255,
        "connected_edges": _unit_map(labels.astype(np.float32)),
        "laplacian_response": _unit_map(np.abs(compute_laplacian_response(image))),
    }
