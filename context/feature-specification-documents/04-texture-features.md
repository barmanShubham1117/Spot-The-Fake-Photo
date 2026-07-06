# Chapter 4 — Texture Features (LBP, GLCM, Entropy)

> **Version:** 1.0  
> **Module:** Texture Analysis  
> **Purpose:** Extract handcrafted texture descriptors that distinguish natural surfaces from display recaptures.

---

# 1. Overview

Texture analysis captures local spatial relationships that are often lost when relying solely on frequency-domain statistics.

Natural photographs typically contain stochastic textures with varying scales, illumination, and depth. Screen recaptures introduce more regular micro-textures due to display sub-pixels, anti-aliasing, resampling, and repeated digital patterns.

This module extracts complementary descriptors based on:

- Local Binary Patterns (LBP)
- Gray Level Co-occurrence Matrix (GLCM)
- Entropy
- Local variance
- Texture uniformity

These descriptors complement the Frequency and Moiré modules.

---

# 2. Objectives

The module shall:

- Characterize local texture statistics.
- Measure randomness and regularity.
- Detect artificial repetitive micro-patterns.
- Produce deterministic, normalized features.
- Execute efficiently on CPU.

---

# 3. Processing Pipeline

```text
Input Image
    ↓
Grayscale
    ↓
Resize (256×256)
    ↓
Optional Denoising
    ↓
LBP Extraction
    ↓
GLCM Computation
    ↓
Entropy Analysis
    ↓
Texture Statistics
    ↓
Normalized Feature Vector
```

---

# 4. Feature Registry

| ID | Feature | Priority |
|----|---------|----------|
| LBP_001 | Uniform Pattern Ratio | Critical |
| LBP_002 | LBP Histogram Entropy | Important |
| LBP_003 | Dominant Pattern Strength | Important |
| GLCM_001 | Contrast | Critical |
| GLCM_002 | Correlation | Important |
| GLCM_003 | Homogeneity | Critical |
| GLCM_004 | Energy (ASM) | Important |
| GLCM_005 | Dissimilarity | Important |
| ENT_001 | Global Entropy | Critical |
| ENT_002 | Local Entropy Mean | Important |
| TEX_001 | Local Variance | Important |
| TEX_002 | Texture Uniformity | Optional |

---

# 5. Local Binary Pattern (LBP)

## Intuition

LBP summarizes the relationship between a pixel and its neighborhood. Display recaptures often produce repetitive local structures that alter the distribution of LBP codes.

### Recommended Parameters

- Radius = 1
- Neighbors = 8
- Uniform LBP mapping

---

## LBP_001 — Uniform Pattern Ratio

### Purpose

Measure the proportion of uniform LBP patterns.

Expected:

- Natural photo → Moderate
- Screen → Higher regularity

Normalization:

Min-Max

Complexity:

O(N)

---

## LBP_002 — LBP Histogram Entropy

Measures randomness of the LBP histogram.

Lower entropy generally indicates more repetitive textures.

---

## LBP_003 — Dominant Pattern Strength

Ratio of the most frequent LBP code to the total histogram count.

Higher values indicate repetitive local structures.

---

# 6. Gray Level Co-occurrence Matrix (GLCM)

## Intuition

GLCM models how often gray-level pairs occur at specific distances and directions.

Recommended settings:

- Distances: 1, 2
- Angles: 0°, 45°, 90°, 135°
- Average features across directions.

---

## GLCM_001 — Contrast

Measures intensity variation.

Natural scenes often exhibit broader contrast distributions.

Complexity:

O(N)

---

## GLCM_002 — Correlation

Measures dependency between neighboring pixels.

Useful for distinguishing structured digital textures.

---

## GLCM_003 — Homogeneity

Measures closeness of gray-level pairs to the matrix diagonal.

Screens frequently exhibit higher local homogeneity.

---

## GLCM_004 — Energy (Angular Second Moment)

Measures texture uniformity.

Higher values imply repeated patterns.

---

## GLCM_005 — Dissimilarity

Measures average gray-level differences.

Complements contrast.

---

# 7. Entropy Features

## ENT_001 — Global Entropy

### Purpose

Quantify overall information content.

Expected:

Natural photos generally exhibit richer entropy than recaptured displays.

Normalization:

Min-Max

---

## ENT_002 — Local Entropy Mean

Compute entropy over sliding windows (e.g., 9×9) and average.

Captures localized texture complexity.

---

# 8. Additional Texture Features

## TEX_001 — Local Variance

Variance computed over fixed neighborhoods.

Detects overly smooth or overly regular textures.

---

## TEX_002 — Texture Uniformity

Measure histogram concentration or inverse variance.

Useful as a supporting descriptor.

---

# 9. Normalization

```text
Raw Feature
    ↓
Validation
    ↓
Clamp Outliers
    ↓
Normalize
    ↓
[0,1]
```

Recommended:

- Min-Max
- Z-score (dataset dependent)

---

# 10. Rule Engine Integration

Suggested contribution:

| Category | Weight |
|----------|-------:|
| Texture Module | 15–20% |

Example evidence:

- High GLCM homogeneity
- Low LBP entropy
- High dominant pattern ratio

---

# 11. Logistic Regression Interface

Output vector:

```text
[
LBP_001,
LBP_002,
LBP_003,
GLCM_001,
GLCM_002,
GLCM_003,
GLCM_004,
GLCM_005,
ENT_001,
ENT_002,
TEX_001,
TEX_002
]
```

All values normalized to [0,1].

---

# 12. Failure Modes

Possible false positives:

- Printed magazines
- Brick walls
- Woven fabric
- Fine mesh
- Repetitive architecture

Possible false negatives:

- Heavy blur
- Extreme compression
- Very low-resolution images

The module is therefore designed to complement, not replace, frequency-domain evidence.

---

# 13. Computational Budget

| Stage | Target |
|-------|--------|
| LBP | <2 ms |
| GLCM | <5 ms |
| Entropy | <3 ms |
| Total Module | <10 ms |

CPU target.

---

# 14. Unit Tests

Every feature must satisfy:

- Deterministic output
- No NaN/Inf
- Stable across repeated execution
- Bounded normalized values
- Runtime within budget

Datasets:

- Natural textures
- Screen recaptures
- White noise
- Checkerboards
- Uniform gray images

---

# 15. Debug Visualizations

Development mode should generate:

- LBP image
- LBP histogram
- GLCM heatmap
- Entropy map
- Local variance map
- Texture feature summary

---

# 16. Future Improvements

Potential enhancements:

- Completed Local Binary Pattern (CLBP)
- Local Ternary Pattern (LTP)
- Gabor filter bank descriptors
- Haralick feature expansion
- Multi-scale texture pyramids

---

# 17. Summary

The Texture Analysis module captures complementary spatial statistics that distinguish natural image textures from digitally recaptured display textures. LBP describes local micro-patterns, GLCM models pixel relationships, and entropy quantifies information richness. Together, these features provide explainable evidence that strengthens the hybrid fraud detection pipeline when combined with frequency, moiré, JPEG, reflection, and photometric modules.
