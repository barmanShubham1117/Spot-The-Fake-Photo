from __future__ import annotations

import numpy as np

from src.features.blur.focus import compute_local_sharpness_map
from src.features.edge.gradients import compute_gradients, validate_grayscale
from src.features.edge.laplacian import compute_laplacian_response


def _unit_map(values: np.ndarray) -> np.ndarray:
    value_range = float(np.ptp(values))
    if value_range == 0.0:
        return np.zeros_like(values, dtype=np.float32)
    return ((values - float(np.min(values))) / value_range).astype(np.float32)


def build_blur_visualizations(gray: np.ndarray) -> dict[str, np.ndarray]:
    """Build lightweight debug arrays for blur and focus analysis."""
    image = validate_grayscale(gray)
    local_sharpness = compute_local_sharpness_map(image)
    normalized_sharpness = _unit_map(local_sharpness)
    sharp_mask = (normalized_sharpness >= 0.5).astype(np.uint8) * 255
    return {
        "laplacian_response": _unit_map(np.abs(compute_laplacian_response(image))),
        "gradient_magnitude": _unit_map(compute_gradients(image)["magnitude"]),
        "local_sharpness": normalized_sharpness,
        "blur_consistency": 1.0 - normalized_sharpness,
        "sharp_region_mask": sharp_mask,
    }
