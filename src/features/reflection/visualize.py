from __future__ import annotations

import numpy as np


def build_reflection_visualizations(gray: np.ndarray) -> dict[str, np.ndarray]:
    """Create lightweight debug arrays for reflection analysis."""
    image = np.asarray(gray, dtype=np.uint8)
    return {
        "highlight_mask": np.zeros_like(image, dtype=np.uint8),
        "glare_heatmap": np.zeros_like(image, dtype=np.float32),
    }
