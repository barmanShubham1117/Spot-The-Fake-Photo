from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from src.preprocessing.loader import load_image


@dataclass(frozen=True)
class ImageMetadata:
    """Metadata describing an input image."""

    width: int
    height: int
    channels: int
    bit_depth: int
    file_size: int
    image_format: str


def extract_metadata(path: Path | str) -> ImageMetadata:
    """Extract basic metadata for an image file."""
    image_path = Path(path)
    image = load_image(image_path)
    return ImageMetadata(
        width=image.shape[1],
        height=image.shape[0],
        channels=image.shape[2] if image.ndim == 3 else 1,
        bit_depth=8,
        file_size=image_path.stat().st_size,
        image_format=image_path.suffix.lower().lstrip("."),
    )
