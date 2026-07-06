from __future__ import annotations

import numpy as np

from src.features.edge.laplacian import compute_laplacian_response


def compute_laplacian_variance_from_response(response: np.ndarray) -> float:
    """Return variance from a precomputed Laplacian response."""
    return float(np.var(response))


def compute_laplacian_variance(gray: np.ndarray) -> float:
    """Return variance of the Laplacian as a blur-resistant sharpness metric."""
    return compute_laplacian_variance_from_response(compute_laplacian_response(gray))
