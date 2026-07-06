"""Moiré interference feature extraction module."""

from src.features.registry import FeatureRegistry


def register_moire_features(registry: FeatureRegistry) -> None:
    """Register the moiré module with the shared feature registry."""
    registry.register("moire", "Moiré interference analysis", "MOIRE")
