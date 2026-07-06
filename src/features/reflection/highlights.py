from __future__ import annotations

import numpy as np


def detect_highlights(gray: np.ndarray) -> tuple[np.ndarray, dict[str, float]]:
    """Return a highlight mask and simple highlight statistics."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    threshold = max(float(np.percentile(image, 95)), 1.0)
    mask = image >= threshold
    highlighted = image[mask]
    if highlighted.size == 0:
        return np.zeros_like(image, dtype=np.uint8), {"ratio": 0.0, "count": 0.0, "largest_area": 0.0}

    total_pixels = float(mask.size)
    return mask.astype(np.uint8), {
        "ratio": float(np.mean(mask)),
        "count": float(np.sum(mask)),
        "largest_area": float(np.max(np.bincount(mask.astype(int).ravel()))) / total_pixels,
    }
