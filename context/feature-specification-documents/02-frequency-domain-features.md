# Chapter 2 — Frequency Domain Features (FFT, Power Spectrum, Periodicity)

> **Version:** 1.0  
> **Module:** Frequency Analysis  
> **Purpose:** Detect periodic spatial artifacts introduced when a digital display is photographed by another camera.

---

# 1. Overview

The frequency-domain module is the cornerstone of the screen-recapture detector. Rather than analyzing pixel values directly, it analyzes how image energy is distributed across spatial frequencies.

Natural scenes generally exhibit smooth, broadband spectra with energy concentrated at low frequencies and gradually decreasing toward higher frequencies.

Screen recaptures often introduce additional periodic structures caused by:

- LCD/OLED sub-pixel layouts
- Pixel grid repetition
- Moiré interference
- Sampling aliasing
- Display refresh artifacts
- Resampling during display rendering

These periodic structures produce characteristic peaks and anisotropic energy distributions in the frequency spectrum.

---

# 2. Objectives

The module shall:

- Detect periodic frequency components.
- Quantify high-frequency energy.
- Measure directional spectral peaks.
- Produce deterministic, normalized features.
- Execute in real time on CPU.

---

# 3. Input Contract

- RGB image
- Converted to grayscale
- Resize to 256×256 (default)
- float32 intensity normalized to [0,1]

---

# 4. Processing Pipeline

```text
Input
 ↓
Grayscale
 ↓
Resize
 ↓
Windowing (Hann)
 ↓
2D FFT
 ↓
FFT Shift
 ↓
Magnitude Spectrum
 ↓
Log Transform
 ↓
Power Spectrum
 ↓
Frequency Features
```

---

# 5. Preprocessing Standards

## Resize

All FFT operations use a fixed spatial resolution to make frequency bins comparable.

Default:

```
256 × 256
```

---

## Grayscale

FFT operates on luminance only.

Recommended:

```python
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
```

---

## Windowing

Before FFT, apply a Hann window to reduce edge discontinuities.

Reason:

FFT assumes periodic boundaries. Abrupt image borders introduce artificial high-frequency components.

---

# 6. FFT Fundamentals

A 2-D FFT transforms spatial information into the frequency domain.

Implementation:

```python
F = np.fft.fft2(gray)
F = np.fft.fftshift(F)
```

Outputs:

- Complex spectrum
- Magnitude
- Phase

Only magnitude is used for handcrafted features.

Magnitude:

```python
M = np.abs(F)
```

Log spectrum:

```python
S = np.log1p(M)
```

---

# 7. Power Spectrum

Power spectrum:

```python
P = M ** 2
```

It represents energy at each frequency location.

The DC component appears at the center after fftshift().

---

# 8. Feature Registry

| ID | Feature | Priority |
|----|----------|----------|
| FFT_001 | FFT Peak Density | Critical |
| FFT_002 | High Frequency Energy Ratio | Critical |
| FFT_003 | Radial Energy Distribution | Critical |
| FFT_004 | Spectral Entropy | Important |
| FFT_005 | Dominant Frequency Strength | Important |
| PS_001 | Ring Energy Ratio | Important |
| PS_002 | Angular Energy Distribution | Important |
| PS_003 | Band Energy Ratio | Important |
| PER_001 | Autocorrelation Periodicity | Critical |
| PER_002 | Grid Regularity | Important |

---

# 9. Feature Specifications

## FFT_001 — FFT Peak Density

### Intuition

Displays create repeated pixel structures producing distinct spectral peaks.

### Algorithm

1. Compute log spectrum.
2. Threshold high-energy pixels.
3. Count isolated local maxima.
4. Normalize by image area.

Expected:

- Real: Low
- Screen: High

Complexity:

```
O(N log N)
```

Normalization:

Min-Max → [0,1]

---

## FFT_002 — High Frequency Energy Ratio

### Intuition

Screen recaptures contain more structured high-frequency content.

Definition:

```
HF Ratio =
Energy outside low-frequency radius
/
Total Energy
```

Expected:

Real < Screen

Normalization:

Min-Max.

---

## FFT_003 — Radial Energy Distribution

Measure energy within concentric frequency rings.

Outputs:

- Inner Ring
- Middle Ring
- Outer Ring

Useful for distinguishing broadband textures from periodic structures.

---

## FFT_004 — Spectral Entropy

Measures randomness of the spectrum.

Low entropy:

- Strong peaks
- Ordered structures

High entropy:

- Natural stochastic texture

---

## FFT_005 — Dominant Frequency Strength

Maximum peak excluding DC component.

Purpose:

Estimate strongest periodic frequency.

---

## PS_001 — Ring Energy Ratio

Energy inside predefined radial bands.

Useful because screens often generate energy concentrated in particular frequency ranges.

---

## PS_002 — Angular Energy Distribution

Measure energy across angles.

Natural images tend to be isotropic.

Displays often exhibit directional bias.

---

## PS_003 — Band Energy Ratio

Compare low, medium and high-frequency bands.

Produces three normalized values.

---

## PER_001 — Autocorrelation Periodicity

Compute inverse FFT autocorrelation.

Detect repeated spacing.

Higher periodicity indicates display grids.

---

## PER_002 — Grid Regularity

Measure spacing consistency between dominant peaks.

Regular spacing strongly suggests man-made display structures.

---

# 10. Normalization

All frequency features are normalized independently.

Pipeline:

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

Methods:

- Min-Max
- Log scaling
- Z-score (optional)

---

# 11. Failure Modes

Potential false positives:

- Brick walls
- Window blinds
- Fabric textures
- Mesh fences

Potential false negatives:

- Defocused displays
- Matte monitors
- Low-resolution captures

These are mitigated by combining frequency features with texture, JPEG, glare and photometric modules.

---

# 12. Computational Budget

Target:

| Stage | Target |
|------|--------|
| Resize | <1 ms |
| FFT | <5 ms |
| Feature Extraction | <5 ms |
| Total Frequency Module | <10 ms |

CPU only.

---

# 13. Rule Engine Integration

Frequency features contribute approximately 35–40% of the total rule score because periodicity is one of the strongest physical indicators of screen recapture.

Example evidence:

- Strong FFT peaks
- High HF energy
- Strong periodic spacing

---

# 14. Logistic Regression Interface

Output vector:

```text
[
FFT_001,
FFT_002,
FFT_003,
FFT_004,
FFT_005,
PS_001,
PS_002,
PS_003,
PER_001,
PER_002
]
```

All values normalized to [0,1].

---

# 15. Unit Tests

Each feature must satisfy:

- Deterministic output
- No NaN/Inf
- Stable under repeated execution
- Bounded output
- Runtime within budget

Test datasets:

- Real photos
- Screen recaptures
- Synthetic checkerboards
- White noise
- Uniform gray image

---

# 16. Debug Visualizations

Generate:

- FFT magnitude spectrum
- Log spectrum
- Power spectrum heatmap
- Radial energy plot
- Angular energy histogram
- Peak overlay
- Autocorrelation map

These visualizations are not used in inference but are mandatory during development and validation.

---

# 17. Summary

The Frequency Domain module provides the strongest physics-based evidence for distinguishing genuine photographs from screen recaptures. It captures periodic structures that are difficult to observe directly in the spatial domain and converts them into compact, explainable numerical descriptors suitable for both the rule engine and the Logistic Regression classifier.
