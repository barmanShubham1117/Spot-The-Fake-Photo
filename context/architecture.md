# Architecture Context

## Stack

| Layer | Technology | Role |
|--------|------------|------|
| Language | Python 3.12+ | Primary implementation language |
| Framework | Python CLI | Lightweight inference and training pipeline |
| Optional Demo UI | Next.js + React + TypeScript | Browser-based camera preview and live prediction interface |
| Computer Vision | OpenCV | Image loading, preprocessing, edge detection, filtering, morphology |
| Numerical Computing | NumPy | Matrix operations, feature computation |
| Scientific Computing | SciPy | Signal processing, FFT utilities, statistical analysis |
| Machine Learning | scikit-learn | Logistic Regression training and inference |
| Image Processing | scikit-image | LBP, GLCM, entropy, texture analysis |
| Model Serialization | joblib | Persist Logistic Regression model and preprocessing artifacts |
| Configuration | YAML | Feature registry, thresholds, fusion weights |
| Logging | Python Logging | Runtime logging and debugging |
| Testing | pytest | Unit and integration testing |
| Benchmarking | time/perf_counter | Latency measurement |
| Documentation | Markdown | Technical documentation and design specifications |

---

# System Boundaries

- `data/` — Owns all datasets, train/validation/test splits, metadata, and evaluation datasets.
- `configs/` — Owns feature registry, normalization parameters, fusion weights, thresholds, and runtime configuration.
- `src/preprocessing/` — Owns image loading, validation, resizing, color-space conversion, denoising, and normalization.
- `src/features/` — Owns all handcrafted feature extraction modules and exposes normalized feature vectors.
- `src/features/frequency/` — Owns FFT, Power Spectrum, Radial Spectrum, and Periodicity feature extraction.
- `src/features/moire/` — Owns Moiré pattern detection and interference analysis.
- `src/features/texture/` — Owns LBP, GLCM, entropy, and texture descriptors.
- `src/features/edge/` — Owns edge, gradient, and sharpness-related feature extraction.
- `src/features/blur/` — Owns focus estimation and blur metrics.
- `src/features/jpeg/` — Owns JPEG artifact and recompression feature extraction.
- `src/features/photometric/` — Owns brightness, contrast, saturation, and illumination statistics.
- `src/features/reflection/` — Owns glare, bloom, and reflection analysis.
- `src/rules/` — Owns the explainable Rule Engine, evidence generation, and module scoring.
- `src/models/` — Owns Logistic Regression training, inference, calibration, and model persistence.
- `src/fusion/` — Owns score fusion, confidence estimation, probability calibration, and final prediction.
- `src/utils/` — Owns shared utilities, constants, helper functions, visualization, and common algorithms.
- `models/` — Owns serialized ML models, scalers, feature ordering, normalization metadata, and configuration artifacts.
- `evaluation/` — Owns benchmarking, accuracy evaluation, ROC analysis, confusion matrices, and reporting.
- `tests/` — Owns unit, integration, regression, and performance tests.
- `predict.py` — Owns the public inference interface required by the assignment.

---

# Storage Model

- **Dataset Storage (`data/`)**
  - Real images
  - Screen recapture images
  - Train/validation/test splits
  - Dataset metadata
  - Evaluation datasets

- **Configuration Storage (`configs/`)**
  - Feature registry
  - Normalization parameters
  - Rule Engine weights
  - Thresholds
  - Runtime configuration

- **Model Storage (`models/`)**
  - Trained Logistic Regression model
  - Feature scaler
  - Feature ordering
  - Calibration parameters
  - Model metadata
  - Version information

- **Generated Artifacts (`outputs/`)**
  - Evaluation reports
  - Benchmark reports
  - Confusion matrices
  - ROC curves
  - Debug visualizations
  - Feature importance reports

- **Logs (`logs/`)**
  - Runtime logs
  - Error logs
  - Performance logs
  - Debug logs

---

# Auth and Access Model

This project is a standalone offline computer vision application.

- No user authentication is required.
- No user accounts exist.
- No remote API is required.
- No cloud storage is required.
- All computation occurs locally.
- Models are loaded from the local filesystem.
- Images are processed entirely on-device.
- No image leaves the local machine.
- The system performs deterministic offline inference.

---

# System Architecture

```
                     Input Image
                          │
                          ▼
                 Image Preprocessing
                          │
                          ▼
                 Feature Extraction Layer
                          │
      ┌───────────────────┼────────────────────┐
      │                   │                    │
      ▼                   ▼                    ▼
 Frequency          Texture Features      Photometric
 Features                │                 Features
      │                  │                    │
      ├──────────┬────────┴────────┬───────────┤
      ▼          ▼                 ▼           ▼
  Moiré      Edge & Gradient    Blur       Reflection
 Features        Features      Features     Features
      │
      ▼
 JPEG Compression Features
      │
      ▼
 Normalized Feature Vector
      │
      ├────────────────────┐
      ▼                    ▼
 Rule Engine      Logistic Regression
      │                    │
      └──────────┬─────────┘
                 ▼
      Confidence Calibration
                 ▼
         Final Probability
                 ▼
          predict.py Output
```

---

# Feature Flow

```
Image

↓

Preprocessing

↓

Feature Modules

↓

Raw Feature Vector

↓

Validation

↓

Normalization

↓

Rule Engine

↓

Logistic Regression

↓

Confidence Calibration

↓

Probability

↓

Output
```

---

# Feature Registry

The system maintains a centralized feature registry.

| Module | Prefix | Approx. Features |
|---------|---------|-----------------:|
| Frequency | FFT_, PS_, PER_ | 10 |
| Moiré | MOIRE_ | 8 |
| Texture | LBP_, GLCM_, ENT_, TEX_ | 12 |
| Edge | EDGE_ | 10 |
| Blur | BLUR_ | 8 |
| JPEG | JPEG_ | 10 |
| Photometric | PHOTO_ | 10 |
| Reflection | REFLECT_ | 10 |

Expected total handcrafted features:

**≈ 75–90 features**

---

# Decision Pipeline

```
Feature Vector

↓

Validation

↓

Normalization

↓

Rule Score

↓

ML Score

↓

Confidence

↓

Final Probability
```

---

# Model Lifecycle

```
Collect Dataset

↓

Extract Features

↓

Normalize

↓

Train Logistic Regression

↓

Evaluate

↓

Serialize Model

↓

predict.py
```

---

# Deployment Model

The system is designed for **offline CPU inference**.

Target platforms:

- Windows
- Linux
- macOS
- Android (future)
- iOS (future)

No GPU is required.

No internet connection is required.

No external API calls are required.

---

# Performance Targets

| Metric | Target |
|---------|--------|
| Image Resize | < 1 ms |
| Feature Extraction | < 25 ms |
| Rule Engine | < 1 ms |
| Logistic Regression | < 1 ms |
| Score Fusion | < 1 ms |
| Total Inference | < 30 ms |
| Model Size | < 1 MB |
| Memory Usage | < 100 MB |

---

# Invariants

1. **Feature extraction modules must remain deterministic.** Given the same input image, every feature must produce identical output across runs.

2. **All handcrafted features must be normalized to the `[0,1]` range before entering the Rule Engine or Logistic Regression model.**

3. **Feature ordering must remain immutable between training and inference.** The feature vector schema is versioned and must never change without retraining the model.

4. **Every feature must have a documented physical interpretation.** No opaque or undocumented features are allowed in the production pipeline.

5. **The Rule Engine must remain fully explainable.** Every positive prediction must be traceable to supporting evidence generated from handcrafted features.

6. **The Logistic Regression model must never receive raw image data.** It consumes only normalized handcrafted feature vectors.

7. **Inference must be CPU-only and offline.** The production inference pipeline must not depend on internet connectivity, cloud services, or GPU acceleration.

8. **The public prediction interface must remain stable.** Running

```bash
python predict.py image.jpg
```

must always return a single floating-point probability between **0.0 (Real Photo)** and **1.0 (Screen Recapture)**.

9. **Failures in individual feature modules must not terminate inference.** Invalid or missing features should be replaced with safe defaults while reducing confidence appropriately.

10. **Every new feature must be registered, documented, unit-tested, benchmarked, and integrated through the Feature Registry before being included in the production system.**