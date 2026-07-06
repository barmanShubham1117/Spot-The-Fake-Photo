from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

from src.preprocessing.colorspace import to_grayscale, to_rgb
from src.preprocessing.loader import load_image
from src.preprocessing.metadata import ImageMetadata, extract_metadata
from src.preprocessing.normalize import normalize_image
from src.preprocessing.orientation import correct_orientation
from src.preprocessing.resize import resize_image
from src.preprocessing.validator import validate_image
from src.utils.config import load_config


@dataclass(frozen=True)
class ProcessedImage:
    """Container for standardized image outputs."""

    original_image: np.ndarray
    rgb_image: np.ndarray
    grayscale_image: np.ndarray
    normalized_image: np.ndarray
    metadata: ImageMetadata


def preprocess(path: Path | str) -> ProcessedImage:
    """Run the preprocessing pipeline on an image path."""
    config = load_config()
    image_path = Path(path)
    image = load_image(image_path)
    validate_image(image)
    image = correct_orientation(image)
    image = resize_image(image, target_size=tuple(config.get("target_size", [256, 256])))
    rgb_image = to_rgb(image)
    grayscale_image = to_grayscale(image)
    normalized_image = normalize_image(rgb_image)
    metadata = extract_metadata(image_path)
    return ProcessedImage(
        original_image=image,
        rgb_image=rgb_image,
        grayscale_image=grayscale_image,
        normalized_image=normalized_image,
        metadata=metadata,
    )
