from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple

import numpy as np

from src.features.blur.extractor import (
    build_blur_feature_vector,
    estimate_blur_from_maps,
)
from src.features.blur.feature_vector import BlurFeature
from src.features.blur.laplacian import compute_laplacian_variance_from_response
from src.features.edge.canny import compute_canny_edges
from src.features.edge.extractor import (
    build_edge_feature_vector,
    compute_edge_summary_from_maps,
)
from src.features.edge.feature_vector import EdgeFeature
from src.features.edge.gradients import compute_gradients, validate_grayscale
from src.features.edge.laplacian import compute_laplacian_response
from src.preprocessing.pipeline import ProcessedImage


@dataclass(frozen=True)
class SpatialFeatureVector:
    """Combined edge and blur vector preserving feature order."""

    features: Tuple[EdgeFeature | BlurFeature, ...]


def extract_spatial_features(image: ProcessedImage) -> SpatialFeatureVector:
    """Extract the complete Phase 06 spatial feature vector."""
    gray = validate_grayscale(np.asarray(image.grayscale_image, dtype=np.uint8))
    gradients = compute_gradients(gray)
    magnitude = gradients["magnitude"]
    edges = compute_canny_edges(gray)
    laplacian = compute_laplacian_response(gray)
    laplacian_variance = compute_laplacian_variance_from_response(laplacian)

    edge_summary = compute_edge_summary_from_maps(
        gray,
        gradients,
        edges,
        laplacian_variance,
    )
    blur_summary = estimate_blur_from_maps(
        gray,
        magnitude,
        edges,
        laplacian,
        laplacian_variance,
    )
    edge_features = build_edge_feature_vector(edge_summary).features
    blur_features = build_blur_feature_vector(blur_summary).features
    return SpatialFeatureVector(features=edge_features + blur_features)
