# Chapter 6 — Blur & Focus Features

> **Version:** 1.0  
> **Module:** Blur & Focus Analysis  
> **Purpose:** Extract handcrafted features that quantify image sharpness, focus quality, and blur characteristics to support screen recapture detection.

---

# 1. Overview

Blur and focus are important cues in image forensics. Although both genuine photographs and screen recaptures can be blurred, they typically exhibit different blur characteristics.

Natural photographs are affected by:

- Lens defocus
- Motion blur
- Depth of field
- Optical aberrations

Screen recaptures introduce an additional optical pipeline:

```
Display
   ↓
Camera Lens
   ↓
Camera Sensor
```

This often produces:

- Crisp digital edges adjacent to slightly blurred regions
- Re-imaging blur
- Display pixel smoothing
- Reduced micro-contrast

This module measures these effects using lightweight handcrafted features.

---

# 2. Objectives

The module shall:

- Estimate image sharpness.
- Detect optical blur.
- Measure focus consistency.
- Produce normalized, deterministic features.
- Execute in real time on CPU.

---

# 3. Processing Pipeline

```text
Input Image
    ↓
Grayscale
    ↓
Resize (256×256)
    ↓
Laplacian
    ↓
Gradient Operators
    ↓
Local Sharpness Maps
    ↓
Blur Statistics
    ↓
Normalized Feature Vector
```

---

# 4. Feature Registry

| ID | Feature | Priority |
|----|---------|----------|
| BLUR_001 | Variance of Laplacian | Critical |
| BLUR_002 | Tenengrad Sharpness | Critical |
| BLUR_003 | Brenner Gradient | Important |
| BLUR_004 | Local Focus Variance | Important |
| BLUR_005 | Sharp Region Ratio | Important |
| BLUR_006 | Blur Consistency | Optional |
| BLUR_007 | Edge Width Estimate | Important |
| BLUR_008 | Multi-scale Sharpness | Important |

---

# 5. Feature Specifications

## BLUR_001 — Variance of Laplacian

### Purpose

Estimate overall sharpness using the variance of the Laplacian response.

### Algorithm

1. Convert to grayscale.
2. Compute Laplacian.
3. Calculate variance.

Expected:

- High → Sharp image
- Low → Blurry image

Normalization:

Log scaling + Min-Max

Complexity:

O(N)

---

## BLUR_002 — Tenengrad Sharpness

### Purpose

Measure focus using Sobel gradient energy.

### Algorithm

1. Compute Sobel X/Y.
2. Compute gradient magnitude.
3. Average squared magnitude above threshold.

Expected:

Higher values correspond to better focus.

---

## BLUR_003 — Brenner Gradient

### Purpose

Estimate blur using intensity differences between pixels separated by two columns.

Advantages:

- Extremely fast
- Robust
- CPU friendly

---

## BLUR_004 — Local Focus Variance

### Purpose

Measure spatial consistency of focus.

Algorithm:

- Divide image into tiles.
- Compute Laplacian variance per tile.
- Calculate variance across tiles.

Useful for identifying partially blurred scenes.

---

## BLUR_005 — Sharp Region Ratio

### Purpose

Measure proportion of image considered "well focused."

Algorithm:

- Threshold local sharpness map.
- Compute ratio of sharp pixels.

---

## BLUR_006 — Blur Consistency

### Purpose

Estimate whether blur is spatially uniform.

Natural photos often contain depth-of-field variation.

Screen recaptures often exhibit more uniform optical blur.

---

## BLUR_007 — Edge Width Estimate

### Purpose

Estimate average transition width across strong edges.

Sharper edges have narrower transition widths.

---

## BLUR_008 — Multi-scale Sharpness

### Purpose

Repeat sharpness estimation across Gaussian pyramid levels.

Aggregate weighted response.

Improves robustness across image scales.

---

# 6. Normalization

```text
Raw Value
    ↓
Validation
    ↓
Outlier Clamp
    ↓
Log Scaling (if required)
    ↓
Min-Max
    ↓
[0,1]
```

---

# 7. Rule Engine Integration

Suggested contribution:

| Category | Weight |
|----------|-------:|
| Blur Module | 10–15% |

Evidence examples:

- Low focus quality
- Uniform blur
- Reduced micro-sharpness
- Wide edge transitions

---

# 8. Logistic Regression Interface

```text
[
BLUR_001,
BLUR_002,
BLUR_003,
BLUR_004,
BLUR_005,
BLUR_006,
BLUR_007,
BLUR_008
]
```

All values normalized to [0,1].

---

# 9. Failure Modes

Possible false positives:

- Intentionally shallow depth of field
- Portrait mode
- Motion blur
- Macro photography

Possible false negatives:

- Extremely sharp display recaptures
- High-quality DSLR recaptures

Blur features should always be interpreted together with frequency, texture, and moiré features.

---

# 10. Computational Budget

| Stage | Target |
|-------|--------|
| Laplacian | <2 ms |
| Sobel | <2 ms |
| Local Statistics | <3 ms |
| Total Module | <8 ms |

CPU target.

---

# 11. Unit Tests

Each feature must satisfy:

- Deterministic output
- Stable across repeated runs
- No NaN/Inf
- Normalized output
- Runtime within target budget

Validation datasets:

- Sharp photographs
- Defocused photographs
- Motion-blurred images
- Screen recaptures
- Synthetic Gaussian blur

---

# 12. Debug Visualizations

Generate:

- Laplacian response map
- Gradient magnitude map
- Local sharpness heatmap
- Blur consistency map
- Sharp-region mask
- Multi-scale sharpness plots

---

# 13. Future Improvements

Potential enhancements:

- CPBD (Cumulative Probability of Blur Detection)
- No-reference blur metrics
- Frequency-domain blur estimation
- Learning-based blur quality assessment
- Device-specific blur calibration

---

# 14. Summary

The Blur & Focus module estimates image sharpness using complementary focus measures including Laplacian variance, Tenengrad, Brenner gradient, and local focus statistics. These lightweight descriptors provide valuable evidence about optical characteristics that, when fused with frequency, moiré, texture, edge, JPEG, reflection, and photometric features, improve the robustness and explainability of the hybrid screen recapture detection system.
