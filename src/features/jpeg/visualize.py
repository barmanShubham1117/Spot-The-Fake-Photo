from __future__ import annotations

import numpy as np


def build_jpeg_visualizations(gray: np.ndarray) -> dict[str, np.ndarray]:
    """Create lightweight debug arrays for JPEG analysis."""
    image = np.asarray(gray, dtype=np.uint8)
    return {
        "blockiness_map": np.zeros_like(image, dtype=np.float32),
        "dct_histogram": np.zeros((64,), dtype=np.float32),
    }
