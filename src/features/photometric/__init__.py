"""Photometric feature extraction module."""

from src.features.registry import FeatureRegistry


def register_photometric_features(registry: FeatureRegistry) -> None:
    """Register the photometric module with the shared feature registry."""
    registry.register("photometric", "Photometric analysis", "PHOTO")
