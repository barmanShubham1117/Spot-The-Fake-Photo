from __future__ import annotations

import numpy as np


def compute_contrast_stats(gray: np.ndarray) -> dict[str, float]:
    """Return contrast and dynamic-range features for a grayscale image."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    return {
        "global_contrast": float(np.std(image) / 255.0),
        "dynamic_range": float(np.percentile(image, 95) - np.percentile(image, 5)) / 255.0,
    }
