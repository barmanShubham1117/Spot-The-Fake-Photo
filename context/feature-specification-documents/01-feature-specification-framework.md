# Spot the Fake Photo
# Chapter 1 — Feature Specification Framework

**Document Version:** 1.0

**Project:** Spot the Fake Photo

**Purpose:** Define the engineering standards, feature contract, normalization strategy, scoring philosophy, and feature registry used throughout the project.

---

# 1. Purpose

This document establishes the engineering contract for every handcrafted feature used by the Screen Recapture Detection System.

It serves as the single source of truth for:

- Feature implementation
- Unit testing
- Feature validation
- Model training
- Rule-based inference
- Documentation
- Future feature additions

Every feature extractor implemented in this project **must conform to this specification**.

---

# 2. Design Philosophy

Unlike traditional deep learning pipelines that learn representations directly from pixels, this project explicitly extracts physically meaningful evidence from the image.

The philosophy is:

```
Image

↓

Physics-based Evidence

↓

Numerical Features

↓

Decision Engine
```

Instead of asking

> "What does the image contain?"

the system asks

> "What physical evidence suggests that this image was photographed from another display?"

Each feature therefore represents one measurable characteristic of the image formation process.

---

# 3. Guiding Principles

Every feature should satisfy the following principles.

---

## 3.1 Physically Meaningful

Each feature must correspond to an observable physical phenomenon.

Examples

✔ Display pixel periodicity

✔ Moiré interference

✔ JPEG recompression

✔ Specular reflections

Avoid

❌ Arbitrary pixel statistics with no physical interpretation.

---

## 3.2 Explainable

Every feature should be understandable by humans.

Example

```
High FFT Peak Density

↓

Strong periodic structures

↓

Likely display pixels
```

Instead of

```
Feature 17 = 0.48391
```

---

## 3.3 Computationally Efficient

Inference must eventually execute on mobile hardware.

Target

```
Feature Extraction

< 15 ms

Laptop CPU
```

Therefore

Avoid

- expensive optimization
- iterative fitting
- large convolutions
- unnecessary image copies

---

## 3.4 Robust

A feature should be relatively insensitive to

- brightness
- contrast
- scaling
- compression quality
- device variation

unless those characteristics are intentionally measured.

---

## 3.5 Independent

Each feature should contribute unique information.

Highly correlated features should be minimized.

Bad example

```
Edge Density

Gradient Density

Gradient Count

```

These measure nearly the same thing.

---

## 3.6 Deterministic

Given the same image

Every feature must always produce exactly the same value.

No randomness.

---

# 4. Feature Engineering Pipeline

```
Input Image

↓

Preprocessing

↓

Feature Extractors

↓

Raw Feature Vector

↓

Normalization

↓

Validated Feature Vector

↓

Rule Engine

↓

Machine Learning

↓

Confidence Calibration
```

---

# 5. Feature Categories

The project divides all handcrafted features into independent modules.

| Module | Purpose |
|----------|----------|
| Frequency | Detect periodic display structures |
| Moiré | Detect interference patterns |
| Texture | Measure local texture statistics |
| Edge | Measure edge characteristics |
| Blur | Estimate optical sharpness |
| JPEG | Detect recompression artifacts |
| Reflection | Detect glossy reflections |
| Photometric | Measure illumination statistics |
| Color | Measure color distributions |
| Geometry *(optional)* | Detect screen-like geometry |

Each module should be independently testable.

---

# 6. Feature Lifecycle

Every feature follows the same lifecycle.

```
Image

↓

Extract

↓

Validate

↓

Normalize

↓

Store

↓

Evaluate

↓

Consume
```

---

# 7. Feature Specification Template

Every feature in this project must follow the template below.

---

## Feature ID

Unique identifier.

Example

```
FFT_001

GLCM_003

JPEG_007
```

---

## Feature Name

Human-readable name.

Example

```
FFT Peak Density
```

---

## Category

One of

- Frequency
- Texture
- Blur
- JPEG
- Reflection
- Photometric
- Color
- Geometry

---

## Purpose

One sentence describing why the feature exists.

Example

> Detect periodic spatial frequencies introduced by display pixels.

---

## Physical Intuition

Describe

- what physical phenomenon is being measured
- why it exists
- why it differs for screens and real photographs

---

## Mathematical Definition

Provide the mathematical formulation.

Example

```
High Frequency Ratio

=

High Frequency Energy

/

Total Energy
```

---

## Input

Specify

- image format
- color space
- resolution

Example

```
RGB

256×256
```

---

## Output

Specify

```
float

Range

0-1
```

or

```
integer

etc.
```

---

## Expected Behaviour

Describe

Expected

Screen

↓

High

Expected

Real

↓

Low

---

## Algorithm

Provide implementation steps.

Example

```
Convert RGB to grayscale

↓

Compute FFT

↓

Shift FFT

↓

Compute magnitude

↓

Extract high-frequency ring

↓

Compute energy ratio
```

---

## Computational Complexity

Provide

Time

```
O(N log N)
```

Space

```
O(N)
```

---

## Expected Value Range

Example

```
0

↓

1
```

or

```
0

↓

500
```

---

## Normalization Strategy

Specify

```
Min-Max

or

Z-score

or

Log

or

Sigmoid

```

---

## Failure Modes

Describe situations where the feature becomes unreliable.

Example

- very blurry images
- overexposed images
- tiny images

---

## Unit Test Requirements

Define

Input

Expected Output

Tolerance

---

## Visualization

Describe debugging visualization.

Example

```
FFT Magnitude Spectrum
```

---

## Contribution

Specify

Contribution to

Rule Engine

Contribution to

Logistic Regression

---

## Priority

One of

```
Critical

Important

Optional
```

---

# 8. Feature Naming Convention

Every feature uses

```
CATEGORY_INDEX
```

Example

```
FFT_001

FFT_002

LBP_001

GLCM_004

JPEG_002
```

Benefits

- searchable
- unique
- versionable

---

# 9. Feature Metadata

Every extracted feature stores metadata.

```python
Feature(
    id="FFT_001",
    name="FFT Peak Density",
    category="Frequency",
    value=0.74,
    normalized=0.81,
    confidence=0.93
)
```

---

# 10. Feature Registry

All features must be registered.

Example

| ID | Name | Category | Priority |
|----|------|----------|----------|
| FFT_001 | FFT Peak Density | Frequency | Critical |
| FFT_002 | High Frequency Ratio | Frequency | Critical |
| FFT_003 | Radial Spectrum Entropy | Frequency | Important |
| MOIRE_001 | Periodicity Score | Moiré | Critical |
| MOIRE_002 | Wavelet Energy | Moiré | Important |
| LBP_001 | Uniform Pattern Ratio | Texture | Important |
| GLCM_001 | Contrast | Texture | Important |
| EDGE_001 | Edge Density | Edge | Important |
| BLUR_001 | Variance of Laplacian | Blur | Critical |
| JPEG_001 | Blockiness Score | JPEG | Critical |
| PHOTO_001 | Highlight Ratio | Photometric | Important |
| REFLECT_001 | Specular Reflection Score | Reflection | Important |

This registry will be expanded as new features are introduced.

---

# 11. Feature Quality Requirements

A feature should satisfy the following checklist before it is accepted.

| Requirement | Status |
|------------|--------|
| Physically meaningful | ✅ |
| Deterministic | ✅ |
| Fast | ✅ |
| Explainable | ✅ |
| Robust | ✅ |
| Unit tested | ✅ |
| Normalized | ✅ |
| Documented | ✅ |

Only features meeting all criteria should be included in the production pipeline.

---

# 12. Normalization Framework

Different features naturally produce values on different scales. A normalization layer converts them into comparable values before they are consumed by the rule engine or the machine learning model.

---

## Why Normalize?

Example

```
Feature A

0.87

Feature B

312.8

Feature C

0.002
```

Without normalization, larger numerical ranges would dominate downstream computations regardless of their actual importance.

---

## Normalization Pipeline

```
Raw Feature

↓

Validate

↓

Handle Outliers

↓

Normalize

↓

Clamp

↓

Final Feature
```

---

## Validation

Before normalization, validate:

- finite number
- not NaN
- not infinite
- within expected operating range

If validation fails:

- replace with default value
- mark confidence as low
- log warning

---

## Outlier Handling

Outliers are clipped using predefined bounds.

Example

```
Expected Range

0

↓

500

Observed

742

↓

Clamp

↓

500
```

This prevents extreme values from destabilizing downstream components.

---

## Supported Normalization Methods

### Min-Max Scaling

Use when the feature has well-defined lower and upper bounds.

Formula:

```
x' = (x - min) / (max - min)
```

Output:

```
0 → 1
```

Typical use:

- Reflection ratio
- Highlight ratio
- Edge density

---

### Z-Score Normalization

Use when the feature approximately follows a Gaussian distribution.

Formula:

```
z = (x - μ) / σ
```

Typical use:

- Gradient statistics
- Texture descriptors

---

### Log Normalization

Used for positively skewed distributions.

Formula:

```
log(1 + x)
```

Typical use:

- FFT energy
- JPEG coefficients

---

### Sigmoid Normalization

Converts arbitrary values into a smooth probability-like scale.

Formula:

```
1 / (1 + e^-x)
```

Useful for features consumed directly by the rule engine.

---

## Clamping

After normalization:

```
value < 0

↓

0

value > 1

↓

1
```

Final normalized range is always

```
0.0

↓

1.0
```

---

# 13. Rule Engine Scoring Philosophy

The rule engine should not behave as a classifier.

Instead, it should behave like a forensic investigator.

Every feature contributes evidence.

Example

```
High FFT

+

Strong Moiré

+

Medium Reflection

↓

High Screen Confidence
```

The score is therefore interpreted as accumulated evidence rather than a hard decision.

---

## Evidence Levels

Each normalized feature contributes one of five evidence levels.

| Score | Evidence |
|--------|----------|
| 0.00–0.20 | Strong evidence against screen |
| 0.20–0.40 | Weak evidence against screen |
| 0.40–0.60 | Neutral |
| 0.60–0.80 | Weak evidence for screen |
| 0.80–1.00 | Strong evidence for screen |

This mapping makes the rule engine easier to interpret and debug.

---

# 14. Logistic Regression Interface

The machine learning model never receives raw image data.

Input:

```
Normalized Feature Vector
```

Example

```
[
0.81,
0.72,
0.41,
0.18,
0.55,
0.92,
...
]
```

Benefits:

- Low-dimensional input
- Fast training
- Explainable coefficients
- Easy feature importance analysis
- Stable inference

---

# 15. Confidence Framework

Every feature carries an associated confidence score indicating the reliability of its measurement.

Confidence may be reduced due to:

- Motion blur
- Low resolution
- Heavy JPEG compression
- Overexposure
- Underexposure
- Sensor noise

Each feature therefore produces:

```text
Feature Value

↓

Normalized Value

↓

Confidence

↓

Explanation
```

This allows downstream components to discount unreliable evidence rather than treating all features equally.

---

# 16. Extensibility Guidelines

Future contributors adding new handcrafted features must:

1. Assign a unique feature ID.
2. Complete the full feature specification template.
3. Implement comprehensive unit tests.
4. Benchmark computational performance.
5. Define normalization strategy.
6. Register the feature in the Feature Registry.
7. Document expected failure modes.
8. Validate the feature independently before integrating it into the rule engine or Logistic Regression pipeline.

---

# 17. Success Criteria

The feature engineering framework will be considered successful if it enables a system that is:

- **Physically grounded:** Every feature corresponds to a real image formation phenomenon.
- **Explainable:** Predictions can be traced back to individual pieces of evidence.
- **Efficient:** Suitable for real-time execution on CPU and mobile hardware.
- **Modular:** Features can be developed, tested, and replaced independently.
- **Scalable:** New features can be added without disrupting the overall architecture.
- **Production-ready:** The same feature vector can drive both deterministic rules and statistical learning.

This framework forms the foundation for all subsequent chapters, where each feature category will be specified in detail with mathematical formulations, implementation algorithms, normalization rules, expected operating ranges, computational complexity, and integration requirements.