"""Texture-analysis feature extraction module."""

from src.features.registry import FeatureRegistry


def register_texture_features(registry: FeatureRegistry) -> None:
    """Register the texture module with the shared feature registry."""
    registry.register("texture", "Texture analysis", "LBP")
