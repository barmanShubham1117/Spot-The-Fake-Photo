"""Reflection and glare feature extraction module."""

from src.features.registry import FeatureRegistry


def register_reflection_features(registry: FeatureRegistry) -> None:
    """Register the reflection module with the shared feature registry."""
    registry.register("reflection", "Reflection and glare analysis", "REFLECT")
