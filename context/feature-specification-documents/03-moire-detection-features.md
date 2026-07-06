# Chapter 3 — Moiré Detection Features

> **Version:** 1.0  
> **Module:** Moiré Detection  
> **Purpose:** Detect interference patterns produced when a camera photographs another digital display.

---

# 1. Overview

Moiré patterns are one of the strongest physical indicators of screen recapture. They arise when two periodic sampling grids interact:

- Camera sensor pixel array
- Display pixel/subpixel grid

Because the grids are sampled at different orientations, pitches, and distances, they generate low-frequency interference patterns that are generally absent in photographs of natural scenes.

This module extracts handcrafted descriptors that quantify these interference effects.

---

# 2. Objectives

The module shall:

- Detect periodic interference patterns.
- Quantify directional aliasing.
- Measure spatial regularity.
- Produce normalized, deterministic features.
- Run efficiently on CPU.

---

# 3. Processing Pipeline

```text
Input Image
    ↓
Grayscale
    ↓
Resize (256×256)
    ↓
Denoise (light Gaussian/Bilateral)
    ↓
FFT / Wavelet
    ↓
Band-pass Filtering
    ↓
Autocorrelation
    ↓
Peak Detection
    ↓
Feature Extraction
```

---

# 4. Design Principles

A valid moiré feature should be:

- Physically motivated
- Robust to moderate lighting changes
- Independent of scene semantics
- Fast to compute
- Explainable

---

# 5. Feature Registry

| ID | Feature | Priority |
|----|---------|----------|
| MOIRE_001 | Moiré Energy Score | Critical |
| MOIRE_002 | Periodicity Strength | Critical |
| MOIRE_003 | Wavelet Band Energy | Important |
| MOIRE_004 | Peak Regularity | Critical |
| MOIRE_005 | Peak Symmetry | Important |
| MOIRE_006 | Directional Consistency | Important |
| MOIRE_007 | Interference Contrast | Optional |
| MOIRE_008 | Multi-scale Moiré Score | Important |

---

# 6. Feature Specifications

## MOIRE_001 — Moiré Energy Score

### Intuition

Strong moiré introduces excess energy in characteristic mid-frequency bands.

### Algorithm

1. Compute FFT.
2. Remove DC region.
3. Apply radial band-pass mask.
4. Sum energy within the mask.
5. Normalize by total spectrum energy.

Expected:

- Real photo → Low
- Screen recapture → High

Normalization:

Min-Max → [0,1]

Complexity:

O(N log N)

---

## MOIRE_002 — Periodicity Strength

### Intuition

Moiré produces repeating oscillatory structures.

### Algorithm

- Compute 2D autocorrelation.
- Ignore center peak.
- Find strongest secondary peaks.
- Measure peak prominence.

Expected:

Real < Screen

---

## MOIRE_003 — Wavelet Band Energy

### Intuition

Wavelets isolate localized periodic textures that FFT may average out.

### Algorithm

- Perform multi-level discrete wavelet transform.
- Compute energy in horizontal, vertical, and diagonal detail bands.
- Aggregate normalized energy.

Expected:

Screen images typically exhibit stronger localized responses.

---

## MOIRE_004 — Peak Regularity

### Intuition

Display interference creates regularly spaced spectral peaks.

### Algorithm

- Detect dominant peaks.
- Measure spacing variance.
- Convert low spacing variance into a higher regularity score.

Expected:

High regularity suggests a display.

---

## MOIRE_005 — Peak Symmetry

### Intuition

Periodic structures create approximately symmetric peaks around the frequency origin.

### Algorithm

- Detect peak pairs.
- Compare distance and magnitude.
- Compute symmetry score.

---

## MOIRE_006 — Directional Consistency

### Intuition

Display grids often create dominant orientations.

### Algorithm

- Build angular histogram of spectral energy.
- Measure concentration.

High concentration ⇒ stronger directional structure.

---

## MOIRE_007 — Interference Contrast

### Intuition

Interference bands often produce alternating bright and dark regions.

### Algorithm

- Band-pass filter.
- Measure local RMS contrast.

---

## MOIRE_008 — Multi-scale Moiré Score

### Intuition

Moiré can appear at multiple spatial scales.

### Algorithm

- Repeat MOIRE_001–MOIRE_004 across image pyramid.
- Aggregate weighted scores.

---

# 7. Normalization

Each feature:

```text
Raw Value
 ↓
Validation
 ↓
Outlier Clamp
 ↓
Normalization
 ↓
[0,1]
```

Recommended:

- Min-Max
- Log scaling for energy
- Z-score when dataset statistics are available

---

# 8. Rule Engine Integration

Suggested contribution:

| Category | Weight |
|----------|-------:|
| Moiré Module | 25–35% |

Evidence examples:

- Strong periodic interference
- Regular spectral peaks
- High wavelet detail energy

---

# 9. Logistic Regression Interface

Output vector:

```text
[
MOIRE_001,
MOIRE_002,
MOIRE_003,
MOIRE_004,
MOIRE_005,
MOIRE_006,
MOIRE_007,
MOIRE_008
]
```

All normalized to [0,1].

---

# 10. Failure Modes

Possible false positives:

- Fine fabric
- Window screens
- Printed halftone patterns
- Brick walls
- Metal mesh

Possible false negatives:

- Defocused displays
- Matte screens
- Low-resolution captures
- Heavy motion blur

These are mitigated by combining this module with frequency, JPEG, reflection, and texture features.

---

# 11. Computational Budget

| Stage | Target |
|-------|--------|
| FFT / Wavelet | <6 ms |
| Peak Detection | <2 ms |
| Feature Extraction | <3 ms |
| Total Module | <12 ms |

CPU target.

---

# 12. Unit Tests

Each feature must satisfy:

- Deterministic output
- No NaN/Inf
- Stable under repeated execution
- Normalized output
- Runtime within budget

Validation datasets:

- Genuine photos
- Screen recaptures
- Synthetic sinusoidal grids
- Checkerboards
- White noise
- Uniform gray images

---

# 13. Debug Visualizations

Development mode should generate:

- FFT magnitude spectrum
- Band-pass response
- Wavelet detail maps
- Autocorrelation heatmap
- Spectral peak overlay
- Angular energy histogram
- Multi-scale feature comparison

---

# 14. Future Improvements

Potential enhancements:

- Steerable filter bank responses
- Gabor filter descriptors
- Learned frequency templates
- Device-specific calibration
- Camera-model adaptive thresholds

---

# 15. Summary

The Moiré Detection module captures one of the most discriminative physical artifacts of screen recapture. By measuring interference energy, periodicity, peak geometry, and multi-scale consistency, it provides robust, interpretable evidence that complements frequency-domain, texture, JPEG, and photometric features. Combined with the hybrid rule engine and Logistic Regression classifier, these descriptors substantially improve generalization to unseen devices and lighting conditions while remaining lightweight enough for real-time, on-device inference.
