from __future__ import annotations

from src.features.jpeg.extractor import extract_jpeg_features
from src.features.photometric.extractor import extract_photometric_features
from src.features.reflection.extractor import extract_reflection_features
from src.preprocessing.pipeline import ProcessedImage


class ForensicsFeatureVector:
    """Container grouping JPEG, photometric, and reflection features."""

    def __init__(self, features: list[object]) -> None:
        self.features = features


def extract_forensics_features(image: ProcessedImage) -> ForensicsFeatureVector:
    """Concatenate JPEG, photometric, and reflection feature vectors."""
    jpeg_features = extract_jpeg_features(image)
    photometric_features = extract_photometric_features(image)
    reflection_features = extract_reflection_features(image)
    all_features = (
        jpeg_features.features + photometric_features.features + reflection_features.features
    )
    return ForensicsFeatureVector(features=list(all_features))
