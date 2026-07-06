from __future__ import annotations

import numpy as np


def build_debug_visualizations(gray: np.ndarray) -> dict[str, np.ndarray]:
    """Create lightweight debug arrays for moiré analysis."""
    image = np.asarray(gray, dtype=np.float32)
    return {
        "fft_magnitude": np.abs(np.fft.fft2(image)),
        "bandpass_response": np.abs(np.fft.fft2(image)),
        "autocorrelation": np.abs(np.fft.fft2(image)),
    }
