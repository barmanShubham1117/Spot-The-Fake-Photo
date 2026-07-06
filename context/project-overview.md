# Spot the Fake Photo
## Project Overview

> **Project Type:** Computer Vision • Image Forensics • Fraud Detection
>
> **Approach:** Hybrid Physics-Inspired Computer Vision + Explainable Machine Learning
>
> **Objective:** Determine whether an input image is a genuine photograph of a real-world scene or a photograph of another display (phone, tablet, laptop, monitor, TV, etc.).

---

# 1. Project Vision

The objective of this project is to build a lightweight, explainable, and production-ready image forensic system capable of distinguishing between:

- **Real Photograph**
- **Photo of a Screen (Screen Recapture)**

Unlike traditional image classification problems, this task is **not object recognition**. The distinguishing characteristics are subtle artifacts introduced during the image formation process rather than the semantic content of the image.

The proposed solution intentionally avoids relying on large end-to-end deep learning models. Instead, it combines classical computer vision, image processing, frequency-domain analysis, handcrafted feature engineering, and a lightweight statistical model to achieve high accuracy while remaining interpretable, efficient, and suitable for mobile deployment.

---

# 2. Problem Statement

A real photograph is captured directly by a camera.

```
Real Scene
      │
      ▼
 Phone Camera
      │
      ▼
 JPEG Image
```

A screen recapture is created through an additional imaging pipeline.

```
Original Scene
       │
       ▼
 Original Camera
       │
       ▼
 Digital Image
       │
       ▼
 Display Device
       │
       ▼
 Phone Camera
       │
       ▼
 JPEG Image
```

The additional display and recapture process introduces several measurable artifacts:

- Display pixel grid
- Moiré patterns
- Frequency periodicity
- Rolling shutter banding
- Double compression artifacts
- Display glare
- Abnormal edge characteristics
- Photometric inconsistencies
- Texture differences

The proposed system exploits these physical artifacts instead of attempting to recognize the displayed content.

---

# 3. Project Goals

## Primary Goals

- Achieve **95%+ accuracy** on unseen images
- Produce a calibrated probability between **0 and 1**
- Execute inference in under **20 ms** on a laptop CPU
- Keep the model compact for mobile deployment
- Ensure predictions remain interpretable

---

## Engineering Goals

- Modular architecture
- Explainable predictions
- Low computational cost
- Mobile-friendly inference
- Production-ready codebase
- Easily extensible feature extraction pipeline
- Optional live demo: a lightweight web page that uses the camera and shows live prediction results

---

# 4. Design Philosophy

This project follows several key design principles.

## Physics Before AI

Instead of asking:

> "Can a neural network recognize a screen?"

The project asks:

> "What physical evidence proves that this image was recaptured from a display?"

The entire system is therefore built around measurable imaging artifacts.

---

## Explainability

Every prediction should answer:

- Why was this image classified as a screen?
- Which artifacts contributed most?
- How confident is the system?

The model should never behave as an opaque black box.

---

## Lightweight Machine Learning

Machine learning is used only where it provides clear value.

Rather than learning visual features directly from pixels, the system learns how to combine carefully engineered, physically meaningful features.

---

## Mobile-First Design

The complete pipeline should be lightweight enough to eventually run entirely on-device.

---

# 5. Solution Overview

The proposed solution consists of three major stages.

```
Image
  │
  ▼
Feature Extraction
  │
  ▼
Two Independent Decision Paths
  │
  ├──────────────┐
  │              │
  ▼              ▼
Rule Engine   Logistic Regression
  │              │
  └──────┬───────┘
         ▼
Confidence Calibration
         ▼
Final Probability
```

The two decision paths complement each other.

- The rule engine provides deterministic reasoning.
- Logistic Regression learns the optimal combination of handcrafted features.

The final prediction is generated after confidence calibration.

---

# 6. High-Level Architecture

```
                    Input Image
                         │
                         ▼
                 Image Preprocessing
                         │
                         ▼
                Feature Extraction Layer
                         │
     ┌─────────────┬─────────────┬─────────────┐
     │             │             │             │
 Frequency      Texture      Photometric   Image Quality
 Features       Features       Features      Features
     │             │             │             │
     └─────────────┴─────────────┴─────────────┘
                         │
                  Feature Vector
                         │
            ┌────────────┴────────────┐
            │                         │
            ▼                         ▼
     Rule-Based Engine      Logistic Regression
            │                         │
            └────────────┬────────────┘
                         ▼
              Confidence Calibration
                         ▼
                 Final Probability
```

---

# 7. Image Processing Pipeline

```
Load Image

↓

Input Validation

↓

Resize

↓

Color Conversion

↓

Image Normalization

↓

Feature Extraction

↓

Feature Normalization

↓

Rule-Based Scoring

↓

Machine Learning Scoring

↓

Confidence Calibration

↓

Probability (0-1)
```

---

# 8. Feature Extraction Layer

The feature extraction layer is the foundation of the project.

Each module captures one specific physical property introduced during screen recapture.

---

## Frequency Features

Purpose:

Detect periodic structures introduced by display pixels.

Potential Features

- FFT peak count
- FFT peak strength
- High-frequency energy ratio
- Radial power spectrum
- Spectral entropy

---

## Moiré Features

Purpose:

Detect interference between the display pixel grid and the camera sensor.

Potential Features

- Periodicity score
- Wavelet energy
- Autocorrelation score
- Band-pass response

---

## Texture Features

Purpose:

Capture differences between natural textures and display textures.

Potential Features

- Local Binary Pattern (LBP)
- Gray Level Co-occurrence Matrix (GLCM)
- Entropy
- Contrast
- Homogeneity
- Correlation

---

## Edge Features

Purpose:

Measure edge sharpness and edge density.

Potential Features

- Canny edge density
- Gradient magnitude
- Sobel statistics
- Laplacian variance

---

## Blur Features

Purpose:

Estimate optical blur.

Potential Features

- Variance of Laplacian
- Blur confidence

---

## JPEG Features

Purpose:

Identify recompression artifacts.

Potential Features

- Blockiness
- DCT coefficient statistics
- Double compression indicators

---

## Photometric Features

Purpose:

Measure light emission characteristics.

Potential Features

- Brightness statistics
- Saturation statistics
- Highlight ratio
- Dynamic range

---

## Reflection Features

Purpose:

Detect glossy screen reflections.

Potential Features

- Specular highlight ratio
- Reflection confidence
- Bright connected components

---

# 9. Rule-Based Decision Engine

The rule engine interprets extracted features using domain knowledge.

Responsibilities

- Normalize feature scores
- Evaluate detector confidence
- Produce explainable evidence
- Generate an interpretable rule score

Example

```
Strong FFT Periodicity

+

High Moiré Energy

+

Visible Reflection

↓

High Screen Confidence
```

Outputs

- Rule Score
- Evidence List
- Confidence

---

# 10. Logistic Regression

The Logistic Regression model receives the normalized feature vector.

Its responsibility is not to learn visual features.

Instead, it learns the optimal combination of handcrafted features.

Advantages

- Extremely small
- Fast inference
- Fully interpretable
- Minimal training data required
- Well calibrated
- Easy to deploy

---

# 11. Confidence Calibration

The project intentionally uses two independent prediction paths.

```
Rule Score

Machine Learning Score

↓

Confidence Analysis

↓

Final Probability
```

Possible scenarios

### High Agreement

```
Rule Score = 0.91

ML Score = 0.89

↓

High Confidence
```

---

### Low Agreement

```
Rule Score = 0.93

ML Score = 0.22

↓

Low Confidence

Requires Investigation
```

Disagreement between the two predictors provides valuable diagnostic information and reduces blind trust in either method.

---

# 12. Explainability Layer

Each prediction should include interpretable evidence.

Example

```
Prediction

SCREEN

Probability

0.94

Evidence

✓ Strong periodic texture

✓ High Moiré response

✓ Visible display reflection

✓ JPEG recompression artifacts

Confidence

High
```

This layer improves debugging, transparency, and future maintenance.

---

# 13. Evaluation Strategy

The system will be evaluated using both classification performance and engineering metrics.

## Classification Metrics

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- Confusion Matrix

---

## Engineering Metrics

- Inference latency
- Feature extraction time
- Model size
- Memory usage
- CPU utilization

---

## Robustness Evaluation

Performance will be tested across

- Different lighting
- Different viewing angles
- OLED displays
- LCD displays
- Phones
- Tablets
- Laptops
- External monitors
- Indoor environments
- Outdoor environments

---

# 14. Deployment Considerations

The architecture is intentionally lightweight.

Future deployment targets include

- Android
- iOS
- Edge devices
- Desktop
- Cloud API

No GPU should be required during inference.

---

# 15. Project Deliverables

The final submission will include

- Source code
- Feature extraction modules
- Rule-based engine
- Logistic Regression training pipeline
- Prediction script (`predict.py`)
- Evaluation scripts
- Benchmark scripts
- Documentation
- Technical report

---

# 16. Why This Architecture

This architecture combines the strengths of classical computer vision and lightweight machine learning while avoiding the limitations of large black-box neural networks.

Rather than learning arbitrary visual representations from a small dataset, the system explicitly models the physical artifacts introduced by screen recapture. Handcrafted feature extraction captures meaningful forensic evidence, the rule-based engine provides transparent reasoning, and Logistic Regression learns an optimal combination of these engineered features without sacrificing interpretability.

The dual-path decision strategy also enables confidence calibration by comparing deterministic reasoning with statistical inference, resulting in predictions that are more robust, explainable, and easier to debug.

The final system is designed to be:

- Accurate
- Explainable
- Fast
- Lightweight
- Mobile-friendly
- Production-ready
- Easily extensible

This approach aligns closely with the objectives of the assignment by prioritizing engineering judgment, practical deployment, and honest evaluation over reliance on large end-to-end deep learning models.