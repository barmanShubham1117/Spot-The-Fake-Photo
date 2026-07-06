"""Blur and focus feature extraction module."""

from src.features.registry import FeatureRegistry


def register_blur_features(registry: FeatureRegistry) -> None:
    """Register the blur module with the shared feature registry."""
    registry.register("blur", "Blur and focus analysis", "BLUR")
