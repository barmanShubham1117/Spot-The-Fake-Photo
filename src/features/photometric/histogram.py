from __future__ import annotations

import numpy as np


def compute_histogram_stats(gray: np.ndarray) -> dict[str, float]:
    """Return histogram skewness and smoothness proxies for a grayscale image."""
    image = np.asarray(gray, dtype=np.uint8)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    hist, _ = np.histogram(image, bins=64, range=(0, 255))
    hist = hist.astype(np.float32)
    hist = hist[hist > 0]
    if hist.size == 0:
        return {"luminance_skew": 0.0, "histogram_smoothness": 0.0}

    smoothness = float(np.std(hist) / (np.mean(hist) + 1e-6))
    skew = float(np.mean((hist - np.mean(hist)) ** 3) / (np.std(hist) + 1e-6) ** 3)
    return {"luminance_skew": skew, "histogram_smoothness": smoothness}
