# Chapter 9 — Reflection & Glare Features

> **Version:** 1.0  
> **Module:** Reflection & Glare Analysis  
> **Purpose:** Detect specular reflections, glare artifacts and emissive display characteristics that indicate an image may be a photograph of a screen.

---

# 1. Overview

Screens are emissive and are commonly protected by glossy glass. When photographed, they frequently exhibit:

- Specular reflections
- Ceiling light reflections
- Window reflections
- Camera reflections
- Blooming around bright regions
- Glare streaks

Although reflections alone are not conclusive, they provide valuable forensic evidence when fused with frequency, texture, JPEG and photometric features.

---

# 2. Objectives

The module shall:

- Detect bright specular highlights.
- Quantify reflection geometry.
- Estimate glare intensity.
- Produce deterministic, normalized descriptors.
- Execute in real time on CPU.

---

# 3. Processing Pipeline

```text
Input Image
    ↓
Resize (256×256)
    ↓
RGB / HSV Conversion
    ↓
Highlight Extraction
    ↓
Connected Component Analysis
    ↓
Reflection Statistics
    ↓
Glare Analysis
    ↓
Normalized Feature Vector
```

---

# 4. Feature Registry

| ID | Feature | Priority |
|----|---------|----------|
| REFLECT_001 | Specular Highlight Ratio | Critical |
| REFLECT_002 | Highlight Count | Important |
| REFLECT_003 | Largest Highlight Area | Important |
| REFLECT_004 | Reflection Compactness | Important |
| REFLECT_005 | Reflection Elongation | Optional |
| REFLECT_006 | Highlight Saturation | Important |
| REFLECT_007 | Glare Intensity Score | Critical |
| REFLECT_008 | Bloom Ratio | Important |
| REFLECT_009 | Reflection Symmetry | Optional |
| REFLECT_010 | Multi-scale Reflection Score | Important |

---

# 5. Detection Strategy

Potential reflection pixels satisfy:

- High luminance
- Low local texture
- Near-saturated intensity
- Connected bright regions

Suggested preprocessing:

- HSV Value channel
- Morphological opening
- Adaptive thresholding
- Connected components

---

# 6. Feature Specifications

## REFLECT_001 — Specular Highlight Ratio

### Purpose

Measure percentage of pixels classified as specular highlights.

Expected:

- Screen recapture → Higher
- Natural scene → Lower (on average)

Normalization:

Min-Max

Complexity:

O(N)

---

## REFLECT_002 — Highlight Count

Count distinct highlight regions after connected-component analysis.

Supports distinguishing one large reflection from many small bright regions.

---

## REFLECT_003 — Largest Highlight Area

Largest connected highlight expressed as image percentage.

Large contiguous highlights frequently occur on glossy displays.

---

## REFLECT_004 — Reflection Compactness

Compactness =

```
4πA / P²
```

where A is component area and P is perimeter.

Useful for distinguishing circular reflections from irregular objects.

---

## REFLECT_005 — Reflection Elongation

Estimate aspect ratio of dominant reflection component.

Useful for detecting elongated window or fluorescent light reflections.

---

## REFLECT_006 — Highlight Saturation

Average HSV saturation within highlight regions.

Separates genuine colored objects from white specular reflections.

---

## REFLECT_007 — Glare Intensity Score

Estimate average brightness surrounding highlight regions.

Higher values indicate glare or blooming.

---

## REFLECT_008 — Bloom Ratio

Ratio of soft transition area around highlights to highlight core.

Useful for identifying optical bloom introduced by displays.

---

## REFLECT_009 — Reflection Symmetry

Measure bilateral similarity of major reflection regions.

Provides supporting evidence for structured reflections.

---

## REFLECT_010 — Multi-scale Reflection Score

Compute reflection statistics across Gaussian pyramid levels.

Aggregate weighted score for robustness.

---

# 7. Normalization

```text
Raw Feature
    ↓
Validation
    ↓
Clamp
    ↓
Min-Max
    ↓
[0,1]
```

Optional log scaling may be applied to component sizes.

---

# 8. Rule Engine Integration

Suggested contribution:

| Category | Weight |
|----------|-------:|
| Reflection Module | 8–12% |

Example evidence:

- Large specular reflection
- Strong glare
- Large bloom region
- High highlight ratio

---

# 9. Logistic Regression Interface

```text
[
REFLECT_001,
REFLECT_002,
REFLECT_003,
REFLECT_004,
REFLECT_005,
REFLECT_006,
REFLECT_007,
REFLECT_008,
REFLECT_009,
REFLECT_010
]
```

All normalized to [0,1].

---

# 10. Failure Modes

Possible false positives:

- Glass tables
- Mirrors
- Metal surfaces
- Water
- Car bodies

Possible false negatives:

- Matte displays
- Anti-glare screen protectors
- Outdoor captures with diffuse lighting

Reflection features should always be fused with other modules.

---

# 11. Computational Budget

| Stage | Target |
|-------|--------|
| Thresholding | <2 ms |
| Components | <3 ms |
| Feature Extraction | <2 ms |
| Total Module | <7 ms |

CPU target.

---

# 12. Unit Tests

Each feature must satisfy:

- Deterministic output
- Stable across repeated runs
- No NaN/Inf
- Normalized range [0,1]
- Runtime within target

Validation datasets:

- Glossy displays
- Matte displays
- Indoor photos
- Outdoor photos
- Synthetic highlight images

---

# 13. Debug Visualizations

Generate:

- Highlight mask
- Connected-component overlay
- Reflection bounding boxes
- Bloom heatmap
- Glare intensity map
- Reflection summary dashboard

---

# 14. Future Improvements

Potential enhancements:

- Polarization-aware cues (multi-frame)
- Learned highlight segmentation
- Environment-aware reflection suppression
- Temporal reflection consistency (video)
- Device-specific glare calibration

---

# 15. Summary

The Reflection & Glare module captures optical artifacts caused by photographing glossy emissive displays. By measuring specular highlights, bloom, glare and reflection geometry, it provides complementary forensic evidence that strengthens the hybrid screen-recapture detector. Although reflections alone are insufficient for classification, they significantly improve confidence when combined with frequency-domain, moiré, texture, edge, blur, JPEG and photometric features.
