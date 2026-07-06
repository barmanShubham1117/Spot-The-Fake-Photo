from __future__ import annotations

import numpy as np


def compute_bandpass_response(gray: np.ndarray) -> np.ndarray:
    """Return a simple band-pass-like response for a grayscale image."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    fft = np.fft.fft2(image)
    fft_shift = np.fft.fftshift(fft)
    magnitude = np.abs(fft_shift)
    center_y, center_x = magnitude.shape[0] // 2, magnitude.shape[1] // 2
    radius = max(1, min(magnitude.shape) // 8)
    response = np.zeros_like(magnitude)
    response[
        center_y - radius : center_y + radius + 1,
        center_x - radius : center_x + radius + 1,
    ] = magnitude[
        center_y - radius : center_y + radius + 1,
        center_x - radius : center_x + radius + 1,
    ]
    return response
