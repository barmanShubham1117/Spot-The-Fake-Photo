from __future__ import annotations

import numpy as np


def build_photometric_visualizations(gray: np.ndarray) -> dict[str, np.ndarray]:
    """Create lightweight debug arrays for photometric analysis."""
    image = np.asarray(gray, dtype=np.uint8)
    return {
        "brightness_histogram": np.zeros(64, dtype=np.float32),
        "saturation_histogram": np.zeros(64, dtype=np.float32),
    }
