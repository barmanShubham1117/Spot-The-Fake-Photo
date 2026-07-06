# Chapter 7 — JPEG Compression Features

> **Version:** 1.0  
> **Module:** JPEG Compression Analysis  
> **Purpose:** Detect compression artifacts and recompression signatures that help distinguish genuine photographs from screen recaptures.

---

# 1. Overview

JPEG compression leaves measurable statistical traces in an image. A screen recapture often experiences multiple image formation stages:

```text
Original Camera
      ↓
JPEG Compression
      ↓
Displayed on Screen
      ↓
Captured Again
      ↓
JPEG Compression
```

This double imaging pipeline can introduce artifacts that differ from those found in a single camera capture.

This module extracts lightweight handcrafted features describing JPEG block structure, DCT statistics, and recompression evidence.

---

# 2. Objectives

The module shall:

- Detect JPEG blocking artifacts.
- Quantify recompression evidence.
- Measure DCT coefficient statistics.
- Produce deterministic, normalized features.
- Execute efficiently on CPU.

---

# 3. Processing Pipeline

```text
Input Image
    ↓
JPEG Decode
    ↓
Grayscale
    ↓
8×8 Block Analysis
    ↓
DCT Statistics
    ↓
Blocking Analysis
    ↓
Compression Features
    ↓
Normalized Feature Vector
```

---

# 4. Feature Registry

| ID | Feature | Priority |
|----|---------|----------|
| JPEG_001 | Blockiness Score | Critical |
| JPEG_002 | Horizontal Boundary Energy | Important |
| JPEG_003 | Vertical Boundary Energy | Important |
| JPEG_004 | DCT AC Energy Ratio | Critical |
| JPEG_005 | High-Frequency DCT Ratio | Important |
| JPEG_006 | Quantization Noise Estimate | Important |
| JPEG_007 | Recompression Consistency Score | Critical |
| JPEG_008 | 8×8 Periodicity Score | Important |
| JPEG_009 | Compression Quality Estimate | Optional |
| JPEG_010 | Multi-scale Blocking Score | Optional |

---

# 5. Feature Specifications

## JPEG_001 — Blockiness Score

### Purpose

Estimate visible discontinuities at 8×8 JPEG block boundaries.

### Algorithm

1. Compute absolute intensity difference across block boundaries.
2. Compare against neighboring non-boundary differences.
3. Normalize by image energy.

Expected:

- Real photo: Low to moderate
- Screen recapture: Moderate to high

Complexity:

O(N)

---

## JPEG_002 — Horizontal Boundary Energy

Measure average discontinuity across horizontal JPEG block borders.

Normalization:

Min-Max

---

## JPEG_003 — Vertical Boundary Energy

Same as JPEG_002 for vertical boundaries.

---

## JPEG_004 — DCT AC Energy Ratio

### Purpose

Measure ratio of AC coefficient energy to total DCT energy.

Lower high-frequency AC energy may indicate repeated compression.

---

## JPEG_005 — High-Frequency DCT Ratio

Estimate proportion of energy contained in high-frequency DCT coefficients.

Useful for identifying excessive smoothing.

---

## JPEG_006 — Quantization Noise Estimate

Estimate residual quantization error using neighboring DCT statistics.

Provides indirect evidence of JPEG quality and repeated compression.

---

## JPEG_007 — Recompression Consistency Score

### Purpose

Estimate evidence of double JPEG compression.

### Algorithm

- Analyze DCT coefficient histograms.
- Measure periodic histogram gaps and irregularities.
- Produce normalized recompression confidence.

Expected:

Higher values suggest recompression.

---

## JPEG_008 — 8×8 Periodicity Score

Measure periodic signal aligned with JPEG block spacing.

Useful even when block artifacts are visually subtle.

---

## JPEG_009 — Compression Quality Estimate

Approximate JPEG quality factor from coefficient statistics.

Supports downstream calibration.

---

## JPEG_010 — Multi-scale Blocking Score

Compute blockiness after downsampling to improve robustness across image sizes.

---

# 6. Normalization

```text
Raw Feature
    ↓
Validation
    ↓
Outlier Clamp
    ↓
Log Scaling (where appropriate)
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
| JPEG Module | 10–15% |

Example evidence:

- Strong block boundaries
- Recompression signature
- Low high-frequency DCT energy

---

# 8. Logistic Regression Interface

```text
[
JPEG_001,
JPEG_002,
JPEG_003,
JPEG_004,
JPEG_005,
JPEG_006,
JPEG_007,
JPEG_008,
JPEG_009,
JPEG_010
]
```

All values normalized to [0,1].

---

# 9. Failure Modes

Possible false positives:

- Images intentionally saved at very low JPEG quality
- Screenshots compressed multiple times
- Social-media recompressed images

Possible false negatives:

- PNG inputs
- Very high-quality JPEGs
- RAW image conversions

JPEG evidence should always be fused with frequency, texture, blur, and photometric features.

---

# 10. Computational Budget

| Stage | Target |
|-------|--------|
| Block Analysis | <2 ms |
| DCT Statistics | <3 ms |
| Feature Extraction | <3 ms |
| Total Module | <8 ms |

CPU target.

---

# 11. Unit Tests

Each feature must satisfy:

- Deterministic output
- No NaN/Inf
- Stable across repeated execution
- Runtime within target
- Output normalized to [0,1]

Validation datasets:

- High-quality JPEG
- Low-quality JPEG
- Double-compressed JPEG
- PNG
- Screen recaptures

---

# 12. Debug Visualizations

Generate:

- Block boundary heatmap
- DCT coefficient histograms
- AC energy map
- Blockiness overlay
- Recompression score distribution
- Quality estimate summary

---

# 13. Future Improvements

Potential enhancements:

- Explicit double-JPEG detectors
- Benford-law DCT analysis
- Camera-specific compression priors
- Deep forensic feature comparison
- Adaptive quality estimation

---

# 14. Summary

The JPEG Compression module measures artifacts introduced by lossy image compression and repeated image formation. By combining blockiness metrics, DCT statistics, recompression evidence, and periodicity analysis, it provides complementary forensic signals that strengthen the hybrid screen recapture detector. These features are computationally lightweight, interpretable, and integrate naturally with the rule engine and Logistic Regression classifier.
