from __future__ import annotations

import numpy as np


def compute_saturation_stats(gray: np.ndarray) -> dict[str, float]:
    """Return simple saturation and colorfulness proxies from grayscale input."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    return {
        "mean_saturation": float(np.mean(image) / 255.0),
        "saturation_variance": float(np.var(image) / 255.0**2),
        "colorfulness_index": float(np.mean(image) / 255.0),
    }
