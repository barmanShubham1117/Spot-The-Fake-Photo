"""Edge and gradient feature extraction module."""

from src.features.registry import FeatureRegistry


def register_edge_features(registry: FeatureRegistry) -> None:
    """Register the edge module with the shared feature registry."""
    registry.register("edge", "Edge and gradient analysis", "EDGE")
