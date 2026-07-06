# Chapter 5 — Edge & Gradient Features

> **Version:** 1.0  
> **Module:** Edge & Gradient Analysis  
> **Purpose:** Extract handcrafted edge and gradient descriptors that distinguish natural photographs from screen recaptures.

---

# 1. Overview

Edge analysis captures transitions in image intensity. Screen recaptures frequently preserve unnaturally crisp digital edges while also introducing aliasing, ringing, and repeated high-frequency transitions from display pixels.

Gradient statistics complement the Frequency, Moiré, and Texture modules by describing the spatial distribution, orientation, and strength of edges in the image.

---

# 2. Objectives

The module shall:

- Detect edge density and sharpness.
- Measure gradient magnitude statistics.
- Characterize edge orientation distributions.
- Quantify edge continuity and complexity.
- Produce deterministic, normalized features suitable for both the Rule Engine and Logistic Regression.

---

# 3. Processing Pipeline

```text
Input Image
    ↓
Grayscale
    ↓
Resize (256×256)
    ↓
Gaussian Blur (optional)
    ↓
Sobel / Scharr
    ↓
Gradient Magnitude & Orientation
    ↓
Canny Edge Detection
    ↓
Edge Statistics
    ↓
Normalized Feature Vector
```

---

# 4. Feature Registry

| ID | Feature | Priority |
|----|---------|----------|
| EDGE_001 | Edge Density | Critical |
| EDGE_002 | Mean Gradient Magnitude | Critical |
| EDGE_003 | Gradient Magnitude Std | Important |
| EDGE_004 | Gradient Orientation Entropy | Important |
| EDGE_005 | Dominant Orientation Ratio | Important |
| EDGE_006 | Edge Continuity Score | Important |
| EDGE_007 | Long Edge Ratio | Optional |
| EDGE_008 | Edge Fragmentation | Important |
| EDGE_009 | Laplacian Sharpness | Critical |
| EDGE_010 | Multi-scale Edge Density | Optional |

---

# 5. Gradient Extraction

Recommended operators:

- Sobel (default)
- Scharr (high precision)
- Laplacian (sharpness)
- Canny (binary edges)

Compute:

- Horizontal gradient (Gx)
- Vertical gradient (Gy)
- Magnitude
- Orientation

---

# 6. Feature Specifications

## EDGE_001 — Edge Density

### Purpose

Measure the fraction of pixels classified as edges.

### Algorithm

1. Run Canny.
2. Count edge pixels.
3. Divide by total pixels.

Expected:

- Real: Moderate
- Screen: Often higher due to digital boundaries

Normalization:

Min-Max

Complexity:

O(N)

---

## EDGE_002 — Mean Gradient Magnitude

Average gradient strength over the image.

Higher values indicate stronger transitions.

---

## EDGE_003 — Gradient Magnitude Standard Deviation

Measures variability of edge strength.

Useful for separating natural scenes from highly regular digital imagery.

---

## EDGE_004 — Gradient Orientation Entropy

Build an orientation histogram (0–180°).

Compute entropy.

Low entropy:

- Strong directional bias.

High entropy:

- Diverse natural structures.

---

## EDGE_005 — Dominant Orientation Ratio

Ratio of strongest orientation bin to total gradient energy.

Displays often contain strong horizontal/vertical bias.

---

## EDGE_006 — Edge Continuity Score

Measure average connected edge length.

Long continuous edges frequently occur in displays, UI elements, and bezels.

---

## EDGE_007 — Long Edge Ratio

Percentage of connected components exceeding a length threshold.

Supports display boundary detection.

---

## EDGE_008 — Edge Fragmentation

Measures fragmentation of connected edge components.

Natural textures often produce fragmented edges.

---

## EDGE_009 — Laplacian Sharpness

Variance of the Laplacian.

Common focus metric.

Higher values generally indicate sharper content.

Normalization:

Log + Min-Max.

---

## EDGE_010 — Multi-scale Edge Density

Repeat EDGE_001 across image pyramid levels.

Aggregate weighted result.

Improves robustness to scale.

---

# 7. Normalization

```text
Raw Feature
    ↓
Validation
    ↓
Clamp
    ↓
Normalize
    ↓
[0,1]
```

Recommended:

- Min-Max
- Log scaling for sharpness
- Z-score (optional)

---

# 8. Rule Engine Integration

Suggested contribution:

| Category | Weight |
|----------|-------:|
| Edge Module | 10–15% |

Evidence examples:

- High edge density
- Strong horizontal/vertical orientation
- High Laplacian sharpness
- Long continuous edges

---

# 9. Logistic Regression Interface

```text
[
EDGE_001,
EDGE_002,
EDGE_003,
EDGE_004,
EDGE_005,
EDGE_006,
EDGE_007,
EDGE_008,
EDGE_009,
EDGE_010
]
```

All values normalized to [0,1].

---

# 10. Failure Modes

Possible false positives:

- Architecture
- Barcodes
- Text documents
- Wire fences
- PCB images

Possible false negatives:

- Motion blur
- Defocus blur
- Low-resolution images
- Strong JPEG compression

These are mitigated through fusion with texture, frequency, JPEG, and photometric modules.

---

# 11. Computational Budget

| Stage | Target |
|-------|--------|
| Sobel / Scharr | <2 ms |
| Canny | <3 ms |
| Feature Extraction | <3 ms |
| Total Module | <8 ms |

CPU target.

---

# 12. Unit Tests

Each feature must satisfy:

- Deterministic output
- Stable across repeated runs
- No NaN/Inf
- Normalized range [0,1]
- Runtime within target

Validation images:

- Uniform image
- Checkerboard
- Natural scene
- Screen recapture
- Synthetic edges

---

# 13. Debug Visualizations

Generate:

- Gradient magnitude map
- Gradient orientation map
- Canny edge map
- Orientation histogram
- Connected component visualization
- Laplacian response
- Multi-scale comparison

---

# 14. Future Improvements

Potential additions:

- Histogram of Oriented Gradients (HOG)
- Edge coherence metrics
- Phase congruency
- Structured forests edge detector
- Learned edge priors

---

# 15. Summary

The Edge & Gradient module characterizes image structure through edge density, sharpness, orientation, continuity, and gradient statistics. These features capture complementary evidence that strengthens screen recapture detection when fused with frequency-domain, moiré, texture, JPEG, reflection, and photometric descriptors. The resulting feature vector is lightweight, explainable, and suitable for real-time CPU inference.
