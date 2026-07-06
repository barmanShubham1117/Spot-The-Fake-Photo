from __future__ import annotations

import cv2
import numpy as np


def compute_edge_connectivity(
    edges: np.ndarray,
    long_edge_threshold: int = 32,
) -> dict[str, float]:
    """Measure continuity, long components, and fragmentation of an edge map."""
    edge_map = (np.asarray(edges) > 0).astype(np.uint8)
    if edge_map.ndim != 2 or edge_map.size == 0:
        raise ValueError("Edge connectivity requires a non-empty 2D edge map.")

    component_count, _, stats, _ = cv2.connectedComponentsWithStats(edge_map, 8)
    areas = stats[1:, cv2.CC_STAT_AREA].astype(np.float32)
    edge_pixels = float(np.count_nonzero(edge_map))
    if areas.size == 0 or edge_pixels == 0.0:
        return {
            "edge_continuity_score": 0.0,
            "long_edge_ratio": 0.0,
            "edge_fragmentation": 0.0,
        }

    height, width = edge_map.shape
    continuity = float(np.mean(areas) / max(height, width))
    long_edge_ratio = float(np.count_nonzero(areas >= long_edge_threshold) / areas.size)
    fragmentation = float((component_count - 1) / edge_pixels)
    return {
        "edge_continuity_score": continuity,
        "long_edge_ratio": long_edge_ratio,
        "edge_fragmentation": fragmentation,
    }
