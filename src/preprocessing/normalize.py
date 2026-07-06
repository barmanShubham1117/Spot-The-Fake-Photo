from __future__ import annotations

import numpy as np


def normalize_image(image: np.ndarray) -> np.ndarray:
    """Normalize an image to float32 in the range [0, 1]."""
    if image.dtype != np.uint8:
        image = image.astype(np.float32)
    else:
        image = image.astype(np.float32) / 255.0
    return image.astype(np.float32, copy=False)
