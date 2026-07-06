# Chapter 10 — Feature Fusion, Rule Engine & Logistic Regression Interface

> **Version:** 1.0  
> **Module:** Decision Fusion & Inference  
> **Purpose:** Define how handcrafted features are validated, normalized, fused, interpreted, and converted into the final probability returned by `predict.py`.

---

# 1. Overview

This chapter specifies the final decision layer of the hybrid screen recapture detector.

The system deliberately separates **feature extraction** from **decision making**.

```text
Image
   ↓
Feature Extraction
   ↓
Normalized Feature Vector
   ├──────────────┐
   │              │
Rule Engine   Logistic Regression
   │              │
   └──────┬───────┘
          ↓
 Confidence Calibration
          ↓
 Final Probability
```

---

# 2. Objectives

The fusion layer shall:

- Validate every feature.
- Normalize heterogeneous feature scales.
- Produce an explainable rule score.
- Produce a statistical ML score.
- Calibrate disagreement.
- Return a probability in `[0,1]`.

---

# 3. Inputs

The fusion layer consumes normalized outputs from all feature modules.

| Module | Prefix |
|--------|--------|
| Frequency | FFT_, PS_, PER_ |
| Moiré | MOIRE_ |
| Texture | LBP_, GLCM_, ENT_, TEX_ |
| Edge | EDGE_ |
| Blur | BLUR_ |
| JPEG | JPEG_ |
| Photometric | PHOTO_ |
| Reflection | REFLECT_ |

Total expected feature count:

```text
≈ 70–90 normalized handcrafted features
```

---

# 4. Validation Pipeline

```text
Raw Feature
    ↓
Finite?
    ↓
Expected Range?
    ↓
Missing Value Handling
    ↓
Normalization
    ↓
Confidence Assignment
```

Rules:

- Replace NaN/Inf with defaults.
- Clamp out-of-range values.
- Record validation warnings.

---

# 5. Feature Normalization

Every feature is mapped to `[0,1]`.

Recommended methods:

- Min-Max
- Log scaling
- Z-score (training only)
- Sigmoid (optional)

Normalization parameters are stored with the trained model to ensure identical inference behavior.

---

# 6. Rule Engine

## Philosophy

The rule engine is an **evidence accumulator**, not a classifier.

Each feature contributes positive, negative, or neutral evidence.

Evidence levels:

| Score | Interpretation |
|------:|----------------|
|0.0–0.2|Strong evidence for REAL|
|0.2–0.4|Weak evidence for REAL|
|0.4–0.6|Neutral|
|0.6–0.8|Weak evidence for SCREEN|
|0.8–1.0|Strong evidence for SCREEN|

---

## Module Weights (Initial)

| Module | Suggested Weight |
|---------|-----------------:|
| Frequency | 0.22 |
| Moiré | 0.20 |
| Texture | 0.15 |
| Edge | 0.10 |
| Blur | 0.08 |
| JPEG | 0.10 |
| Photometric | 0.07 |
| Reflection | 0.08 |

Weights are engineering priors and may be tuned using validation data.

---

## Rule Score

```text
Rule Score =
Σ(Module Weight × Module Score)
```

Output:

```text
rule_score ∈ [0,1]
```

---

## Evidence Generation

The engine produces human-readable explanations.

Example:

```text
Prediction: SCREEN

Evidence:
✓ Strong periodic FFT peaks
✓ High Moiré energy
✓ Elevated JPEG blockiness
✓ Large specular reflection
```

---

# 7. Logistic Regression Interface

## Input

Ordered normalized feature vector.

Example:

```text
[
FFT_001,
FFT_002,
...
REFLECT_010
]
```

Feature order is fixed and versioned.

---

## Training

Algorithm:

- Logistic Regression
- L2 regularization
- Class-balanced weights (if required)

Training inputs:

- Normalized handcrafted features
- Binary labels:
  - 0 = Real
  - 1 = Screen

Outputs:

- Model coefficients
- Intercept
- Feature importance ranking

---

## Inference

Produces

```text
ml_score ∈ [0,1]
```

using predicted probability for the positive class.

---

# 8. Confidence Calibration

Two independent scores are available:

```text
rule_score
ml_score
```

Agreement increases confidence.

Disagreement lowers confidence.

Example:

| Rule | ML | Confidence |
|-----:|---:|-----------|
|0.92|0.90|High|
|0.18|0.15|High|
|0.91|0.42|Medium|
|0.88|0.12|Low|

Suggested disagreement metric:

```text
|rule_score - ml_score|
```

---

# 9. Final Probability

Recommended fusion:

```text
final_probability =
α × ml_score +
(1-α) × rule_score
```

Default:

```text
α = 0.60
```

Confidence may optionally reduce certainty when disagreement exceeds a threshold.

---

# 10. Decision Threshold

Default threshold:

```text
P(Screen) >= 0.50
```

Production threshold should be selected using validation ROC analysis.

Suggested operating point:

- High recall for fraud detection.
- Controlled false-positive rate.

---

# 11. Explainability Contract

Every inference returns:

```text
{
  probability,
  rule_score,
  ml_score,
  confidence,
  top_positive_features,
  top_negative_features
}
```

Only `probability` is required by `predict.py`; the remaining fields support debugging and evaluation.

---

# 12. Model Persistence

Artifacts:

```text
models/
├── logistic_regression.pkl
├── scaler.json
├── feature_registry.json
├── feature_order.json
└── fusion_config.yaml
```

---

# 13. Computational Budget

| Stage | Target |
|-------|--------|
| Normalization | <1 ms |
| Rule Engine | <1 ms |
| Logistic Regression | <1 ms |
| Fusion | <1 ms |
| Total Decision Layer | <3 ms |

---

# 14. Failure Handling

If one or more feature modules fail:

- Use default normalized values.
- Reduce confidence.
- Continue inference.
- Log diagnostic information.

The system should degrade gracefully rather than fail.

---

# 15. Unit Tests

Required tests:

- Feature ordering consistency
- Normalization correctness
- Rule score reproducibility
- ML inference reproducibility
- Fusion correctness
- Probability bounds
- Confidence calculation
- Missing feature handling

---

# 16. Benchmarking

Report:

- End-to-end latency
- Decision-layer latency
- Memory footprint
- Model size
- CPU utilization

---

# 17. Production Considerations

- Version every feature registry.
- Keep feature order immutable.
- Persist normalization parameters.
- Monitor feature drift.
- Recalibrate thresholds using newly collected fraud samples.
- Retrain Logistic Regression only after validating new feature distributions.

---

# 18. Deliverables

This module provides:

- Normalized feature vector
- Rule-based score
- Logistic Regression probability
- Confidence estimate
- Final fused probability
- Explainability metadata

The public interface exposed by `predict.py` remains:

```bash
python predict.py image.jpg
```

Output:

```text
0.93
```

where:

- `0.0` = Real Photo
- `1.0` = Screen Recapture

---

# 19. Summary

The fusion layer combines deterministic forensic reasoning with lightweight statistical learning. Handcrafted features capture the physical evidence of screen recapture, the Rule Engine provides transparent evidence accumulation, and Logistic Regression learns the optimal combination of those features. Confidence calibration reconciles both decision paths into a single probability while preserving interpretability, robustness, and mobile-friendly performance.
