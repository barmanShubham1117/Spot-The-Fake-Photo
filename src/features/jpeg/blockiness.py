from __future__ import annotations

import numpy as np


def compute_blockiness(gray: np.ndarray) -> dict[str, float]:
    """Return simple blockiness and boundary-energy statistics."""
    image = np.asarray(gray, dtype=np.float32)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    horizontal = np.abs(np.diff(image, axis=1))
    vertical = np.abs(np.diff(image, axis=0))
    block_size = 8
    horizontal_boundaries = []
    vertical_boundaries = []
    for row in range(0, image.shape[0]):
        for col in range(0, image.shape[1] - block_size, block_size):
            horizontal_boundaries.append(float(abs(image[row, col + block_size - 1] - image[row, col + block_size])))
    for row in range(0, image.shape[0] - block_size, block_size):
        for col in range(0, image.shape[1]):
            vertical_boundaries.append(float(abs(image[row + block_size - 1, col] - image[row + block_size, col])))

    if not horizontal_boundaries:
        horizontal_boundaries = [0.0]
    if not vertical_boundaries:
        vertical_boundaries = [0.0]

    return {
        "blockiness": float(np.mean(horizontal_boundaries) + np.mean(vertical_boundaries)) / 2.0,
        "horizontal_boundary_energy": float(np.mean(horizontal_boundaries)),
        "vertical_boundary_energy": float(np.mean(vertical_boundaries)),
    }
