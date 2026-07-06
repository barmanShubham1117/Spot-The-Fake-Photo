# Phase 10 — Machine Learning Pipeline

> **Phase ID:** P10  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Implement the complete **Machine Learning Pipeline** for training, evaluating, versioning, and serving a lightweight Logistic Regression model using the handcrafted feature vectors produced by the Unified Feature Engine.

This phase implements the Machine Learning portion of **Chapter 10 – Feature Fusion, Rule Engine & Logistic Regression Interface**.

---

# 2. Objectives

By the end of this phase:

- A reproducible training pipeline exists.
- Logistic Regression is trained only on handcrafted features.
- Feature normalization is persisted.
- Model versioning is implemented.
- Evaluation metrics are generated.
- Models can be loaded for inference.

---

# 3. Scope

## In Scope

- Dataset loading
- Feature extraction orchestration
- Train / validation split
- Feature scaling
- Logistic Regression training
- Hyperparameter configuration
- Model serialization
- Model evaluation
- ROC, PR, Confusion Matrix
- Feature importance reporting
- Unit, integration and performance tests

## Out of Scope

- Rule Engine
- Probability fusion
- Final CLI
- Web UI

---

# 4. Dependencies

Required:

- Phases 01–09 complete
- Unified Feature Engine
- Feature Registry
- Rule Engine (for comparison only)

---

# 5. Directory Structure

```text
src/models/
├── __init__.py
├── trainer.py
├── inference.py
├── dataset.py
├── scaler.py
├── serializer.py
├── evaluator.py
├── metrics.py
├── versioning.py
├── feature_importance.py
└── exceptions.py

scripts/
├── train.py
└── evaluate.py

models/
├── logistic_regression.pkl
├── scaler.pkl
├── feature_order.json
├── feature_registry.json
└── metadata.json

tests/models/
```

---

# 6. Training Pipeline

```text
Dataset
   ↓
Preprocessing
   ↓
Unified Feature Engine
   ↓
Feature Matrix (X)
   ↓
Labels (y)
   ↓
Train / Validation Split
   ↓
Feature Scaling
   ↓
Logistic Regression Training
   ↓
Evaluation
   ↓
Model Serialization
```

---

# 7. Model Requirements

Algorithm:

- Logistic Regression

Recommended configuration:

- Solver: lbfgs
- Penalty: L2
- max_iter ≥ 1000
- random_state fixed
- class_weight configurable

The model **must never consume raw pixels**.

---

# 8. Public Interfaces

```python
train(dataset_path: Path) -> ModelArtifacts

predict(features: UnifiedFeatureVector) -> float

load_model(model_dir: Path)

evaluate(model, dataset)
```

---

# 9. Data Contracts

## ModelArtifacts

Contains:

- trained model
- scaler
- feature order
- registry version
- metadata
- training metrics

Feature ordering must exactly match inference ordering.

---

# 10. Feature Scaling

Supported:

- StandardScaler
- MinMaxScaler (optional)

Persist fitted scaler alongside the model.

Scaling parameters must never be recomputed during inference.

---

# 11. Evaluation

Generate:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- PR-AUC
- Confusion Matrix
- Feature coefficients

Target:

> Validation Accuracy ≥ 95% (assignment goal)

---

# 12. Model Serialization

Persist:

```text
logistic_regression.pkl
scaler.pkl
feature_order.json
feature_registry.json
metadata.json
```

Metadata should include:

- model version
- training date
- feature count
- sklearn version
- git commit (optional)

---

# 13. Debug Outputs

Development mode should generate:

- ROC curve
- Precision-Recall curve
- Confusion matrix
- Feature coefficient ranking
- Calibration plot
- Training summary

---

# 14. Performance Targets

| Component | Target |
|-----------|-------:|
| Model Load | <50 ms |
| Prediction | <1 ms |
| Training | Offline |
| Model Size | <1 MB |

CPU only.

---

# 15. Testing

### Unit Tests

- Dataset loader
- Feature scaling
- Model training
- Serialization
- Model loading
- Prediction consistency

### Integration Tests

- Unified Feature Engine integration
- Rule Engine compatibility
- End-to-end training

### Performance Tests

- Model load latency
- Prediction latency
- Memory usage

---

# 16. Acceptance Criteria

- Logistic Regression trains successfully.
- Serialized artifacts produced.
- Inference reproduces training feature order.
- Evaluation metrics generated.
- Tests pass.
- Performance targets satisfied.

---

# 17. Definition of Done

- [ ] Dataset pipeline implemented
- [ ] Training pipeline implemented
- [ ] Evaluation pipeline implemented
- [ ] Model serialization implemented
- [ ] Feature scaling persisted
- [ ] Public APIs documented
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] Benchmark completed
- [ ] Progress tracker updated

---

# 18. Deliverables

- Training pipeline
- Inference pipeline
- Serialized model artifacts
- Evaluation reports
- Feature importance report
- Automated test suite
- Benchmark report
- Production-ready ML interface for Phase 11 (Decision Fusion)
