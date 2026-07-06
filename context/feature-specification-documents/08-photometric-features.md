# Chapter 8 — Photometric Features

> **Version:** 1.0  
> **Module:** Photometric Analysis  
> **Purpose:** Extract illumination, brightness, contrast, color and highlight features that help distinguish genuine photographs from screen recaptures.

---

# 1. Overview

Photometric analysis studies how light is distributed throughout an image.

Unlike real-world objects, digital displays emit light rather than reflect it. This difference often produces measurable changes in:

- Brightness distribution
- Contrast
- Dynamic range
- Saturation
- Highlight characteristics
- Color statistics

These cues are weak individually but become powerful when combined with frequency, texture, JPEG and reflection features.

---

# 2. Objectives

The module shall:

- Measure global and local illumination statistics.
- Detect characteristics of emissive displays.
- Produce lightweight, deterministic descriptors.
- Complement other feature modules.
- Execute efficiently on CPU.

---

# 3. Processing Pipeline

```text
Input Image
    ↓
Resize
    ↓
RGB / HSV / LAB Conversion
    ↓
Brightness Analysis
    ↓
Contrast Analysis
    ↓
Color Statistics
    ↓
Highlight Detection
    ↓
Photometric Features
    ↓
Normalization
```

---

# 4. Feature Registry

| ID | Feature | Priority |
|----|---------|----------|
| PHOTO_001 | Mean Brightness | Critical |
| PHOTO_002 | Brightness Std Dev | Critical |
| PHOTO_003 | Global Contrast | Important |
| PHOTO_004 | Dynamic Range | Important |
| PHOTO_005 | Highlight Ratio | Critical |
| PHOTO_006 | Mean Saturation | Important |
| PHOTO_007 | Saturation Variance | Important |
| PHOTO_008 | Colorfulness Index | Important |
| PHOTO_009 | LAB Luminance Skew | Optional |
| PHOTO_010 | Histogram Smoothness | Optional |

---

# 5. Color Spaces

Recommended color spaces:

- RGB
- HSV
- LAB

HSV is preferred for brightness and saturation.

LAB is preferred for luminance consistency.

---

# 6. Feature Specifications

## PHOTO_001 — Mean Brightness

### Purpose

Average image luminance.

Expected:

- Display recaptures frequently exhibit elevated global brightness.

Normalization:

Min-Max.

Complexity:

O(N)

---

## PHOTO_002 — Brightness Standard Deviation

Measures illumination spread.

Useful for distinguishing emissive displays from naturally illuminated scenes.

---

## PHOTO_003 — Global Contrast

Estimate RMS contrast.

Higher or lower contrast alone is not decisive but provides supporting evidence.

---

## PHOTO_004 — Dynamic Range

Difference between high and low intensity percentiles.

Displays often compress usable dynamic range.

---

## PHOTO_005 — Highlight Ratio

Percentage of pixels above a high intensity threshold.

Glossy displays commonly contain concentrated highlight regions.

---

## PHOTO_006 — Mean Saturation

Average saturation in HSV space.

Recaptured displays may exhibit altered saturation due to display gamut and camera processing.

---

## PHOTO_007 — Saturation Variance

Measures variability of saturation across the image.

---

## PHOTO_008 — Colorfulness Index

Estimate perceived color richness using opponent color channels.

Supports differentiation between natural scenes and digitally reproduced content.

---

## PHOTO_009 — LAB Luminance Skew

Measures asymmetry of luminance distribution in LAB color space.

Useful for calibration.

---

## PHOTO_010 — Histogram Smoothness

Measures smoothness of luminance histogram.

Repeated processing pipelines may alter histogram shape.

---

# 7. Normalization

```text
Raw Value
    ↓
Validation
    ↓
Outlier Clamp
    ↓
Min-Max / Z-score
    ↓
[0,1]
```

---

# 8. Rule Engine Integration

Suggested contribution:

| Category | Weight |
|----------|-------:|
| Photometric Module | 8–12% |

Example evidence:

- Elevated brightness
- High highlight ratio
- Reduced dynamic range
- Abnormal saturation statistics

---

# 9. Logistic Regression Interface

```text
[
PHOTO_001,
PHOTO_002,
PHOTO_003,
PHOTO_004,
PHOTO_005,
PHOTO_006,
PHOTO_007,
PHOTO_008,
PHOTO_009,
PHOTO_010
]
```

All values normalized to [0,1].

---

# 10. Failure Modes

Possible false positives:

- Bright outdoor scenes
- Snow
- White walls
- Studio lighting
- HDR photographs

Possible false negatives:

- Dark display content
- Matte displays
- Low brightness settings

Photometric evidence should never be used in isolation.

---

# 11. Computational Budget

| Stage | Target |
|-------|--------|
| Color Conversion | <2 ms |
| Histogram Statistics | <2 ms |
| Feature Extraction | <3 ms |
| Total Module | <7 ms |

CPU target.

---

# 12. Unit Tests

Each feature must satisfy:

- Deterministic output
- No NaN/Inf
- Stable across repeated execution
- Normalized range [0,1]
- Runtime within target

Validation datasets:

- Indoor photos
- Outdoor photos
- Screen recaptures
- Overexposed images
- Underexposed images

---

# 13. Debug Visualizations

Generate:

- Brightness histogram
- Saturation histogram
- LAB luminance histogram
- Highlight mask
- Dynamic range plot
- Colorfulness summary

---

# 14. Future Improvements

Potential enhancements:

- Illumination invariant descriptors
- Retinex-based features
- Local tone mapping analysis
- Color constancy estimation
- Display-specific color calibration

---

# 15. Summary

The Photometric module captures global illumination, contrast, brightness, saturation and highlight statistics that arise from differences between emissive displays and naturally illuminated scenes. While these cues are weaker than frequency-domain or moiré evidence, they significantly improve robustness when fused with the other handcrafted feature modules in the hybrid screen recapture detection system.
