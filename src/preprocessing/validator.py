from __future__ import annotations

import numpy as np

from src.preprocessing.exceptions import InvalidImageError


def validate_image(image: np.ndarray) -> None:
    """Validate that an image array is suitable for preprocessing."""
    if not isinstance(image, np.ndarray):
        raise InvalidImageError("Image must be a NumPy array")
    if image.ndim not in {2, 3}:
        raise InvalidImageError("Image must be 2D or 3D")
    if image.size == 0:
        raise InvalidImageError("Image array is empty")
    if image.shape[0] <= 0 or image.shape[1] <= 0:
        raise InvalidImageError("Image dimensions must be non-zero")
    if not (
        np.issubdtype(image.dtype, np.integer) or np.issubdtype(image.dtype, np.floating)
    ):
        raise InvalidImageError("Unsupported image dtype")
    if image.ndim == 3 and image.shape[2] not in {1, 3, 4}:
        raise InvalidImageError("Image must have 1, 3, or 4 channels")
