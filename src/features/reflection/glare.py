from __future__ import annotations

import numpy as np


def compute_glare_stats(gray: np.ndarray) -> dict[str, float]:
    """Return simple glare and bloom proxy metrics from a grayscale image."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    threshold = max(float(np.percentile(image, 90)), 1.0)
    above_threshold = image >= threshold
    if not np.any(above_threshold):
        return {"glare_intensity": 0.0, "bloom_ratio": 0.0}

    return {
        "glare_intensity": float(np.mean(image[above_threshold])) / 255.0,
        "bloom_ratio": float(np.mean(above_threshold)),
    }
