from __future__ import annotations

import numpy as np


def build_texture_visualizations(gray: np.ndarray) -> dict[str, np.ndarray]:
    """Create lightweight debug arrays for texture analysis."""
    image = np.asarray(gray, dtype=np.uint8)
    return {
        "lbp": np.zeros_like(image, dtype=np.uint8),
        "entropy_map": np.zeros_like(image, dtype=np.float32),
        "variance_map": np.zeros_like(image, dtype=np.float32),
    }
