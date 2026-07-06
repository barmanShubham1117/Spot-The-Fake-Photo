"""Frequency-domain feature extraction module."""

from src.features.registry import FeatureRegistry


def register_frequency_features(registry: FeatureRegistry) -> None:
    """Register the frequency module with the shared feature registry."""
    registry.register("frequency", "Frequency-domain analysis", "FFT")
