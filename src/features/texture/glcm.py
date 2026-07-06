from __future__ import annotations

import numpy as np


def compute_glcm(gray: np.ndarray) -> dict[str, float]:
    """Return simple GLCM summary statistics for a grayscale image."""
    image = np.asarray(gray, dtype=np.uint8)
    if image.ndim != 2:
        raise ValueError("gray must be a 2D array")

    levels = 256
    glcm = np.zeros((levels, levels), dtype=np.float32)
    for row in range(image.shape[0] - 1):
        for col in range(image.shape[1] - 1):
            a = image[row, col]
            b = image[row, col + 1]
            glcm[a, b] += 1.0

    glcm /= max(glcm.sum(), 1.0)
    contrast = float(np.sum(((np.indices(glcm.shape)[0] - np.indices(glcm.shape)[1]) ** 2) * glcm))
    correlation = float(np.sum((np.indices(glcm.shape)[0] * np.indices(glcm.shape)[1]) * glcm))
    homogeneity = float(np.sum(glcm / (1.0 + np.abs(np.indices(glcm.shape)[0] - np.indices(glcm.shape)[1]))))
    energy = float(np.sum(glcm**2))
    dissimilarity = float(np.sum(np.abs(np.indices(glcm.shape)[0] - np.indices(glcm.shape)[1]) * glcm))
    return {
        "contrast": contrast,
        "correlation": correlation,
        "homogeneity": homogeneity,
        "energy": energy,
        "dissimilarity": dissimilarity,
    }
