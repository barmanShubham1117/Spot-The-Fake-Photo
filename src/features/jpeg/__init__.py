"""JPEG compression feature extraction module."""

from src.features.registry import FeatureRegistry


def register_jpeg_features(registry: FeatureRegistry) -> None:
    """Register the JPEG module with the shared feature registry."""
    registry.register("jpeg", "JPEG compression analysis", "JPEG")
