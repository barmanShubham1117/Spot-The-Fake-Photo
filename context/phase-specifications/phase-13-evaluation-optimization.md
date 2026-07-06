# Phase 13 — Evaluation & Optimization

> **Phase ID:** P13  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Evaluate, benchmark, analyze, and optimize the complete screen recapture detection system to meet the assignment goals for accuracy, latency, robustness, and explainability.

---

# 2. Objectives

By the end of this phase:

- The entire inference pipeline is evaluated.
- Accuracy is measured on held-out datasets.
- Latency and memory usage are benchmarked.
- Error cases are analyzed.
- Decision thresholds are optimized.
- A final performance report is generated.

---

# 3. Scope

## In Scope

- Model evaluation
- Rule Engine evaluation
- End-to-end evaluation
- Benchmarking
- Error analysis
- Threshold tuning
- Feature ablation
- Calibration assessment
- Performance optimization
- Report generation

## Out of Scope

- New feature engineering
- UI development
- Dataset collection
- Major architectural changes

---

# 4. Dependencies

Required:

- Phases 01–12 complete
- Evaluation dataset
- Trained Logistic Regression model
- Rule Engine
- Decision Fusion pipeline

---

# 5. Directory Structure

```text
evaluation/
├── benchmark.py
├── evaluate.py
├── metrics.py
├── latency.py
├── calibration.py
├── ablation.py
├── threshold_search.py
├── error_analysis.py
├── reporting.py
└── visualization.py

outputs/
├── reports/
├── confusion_matrix/
├── roc/
├── pr/
├── calibration/
├── feature_importance/
└── benchmarks/

tests/evaluation/
```

---

# 6. Evaluation Pipeline

```text
Evaluation Dataset
        ↓
End-to-End Inference
        ↓
Predictions
        ↓
Metrics
        ↓
Error Analysis
        ↓
Threshold Search
        ↓
Benchmarking
        ↓
Final Report
```

---

# 7. Metrics

Compute:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC
- PR-AUC
- Balanced Accuracy
- False Positive Rate
- False Negative Rate
- Matthews Correlation Coefficient

Primary assignment target:

- **Accuracy ≥ 95%**

---

# 8. Latency & Resource Benchmarking

Measure:

- Startup latency
- Image preprocessing latency
- Feature extraction latency
- Rule Engine latency
- Logistic Regression latency
- Decision Fusion latency
- Total inference latency
- Peak memory usage
- CPU utilization
- Model size

Document hardware specifications.

---

# 9. Feature Ablation Study

Evaluate performance by disabling each module independently:

- Frequency
- Moiré
- Texture
- Spatial
- JPEG
- Photometric
- Reflection

Report performance impact and relative feature importance.

---

# 10. Threshold Optimization

Evaluate thresholds from 0.00 to 1.00.

Identify operating points for:

- Maximum accuracy
- Maximum F1
- Minimum false positives
- Minimum false negatives

Persist the selected production threshold.

---

# 11. Error Analysis

Categorize failures:

- False Positives
- False Negatives

For each error:

- Predicted probability
- Rule score
- ML score
- Dominant features
- Likely root cause
- Recommended improvement

---

# 12. Calibration Assessment

Evaluate:

- Reliability diagram
- Expected Calibration Error (ECE)
- Brier Score
- Confidence distribution

Determine whether probability calibration requires refinement.

---

# 13. Optimization Guidelines

Optimize only after correctness is verified.

Focus on:

- Removing redundant computation
- Vectorization
- Memory reuse
- Configuration tuning
- Threshold tuning

Do not change feature definitions without updating specifications.

---

# 14. Reports

Generate:

- Accuracy report
- Benchmark report
- Confusion matrix
- ROC curve
- Precision-Recall curve
- Calibration report
- Feature importance report
- Error analysis report
- Assignment summary report

---

# 15. Performance Targets

| Metric | Target |
|---------|-------:|
| Accuracy | ≥95% |
| End-to-End Latency | <30 ms |
| Rule Engine | <3 ms |
| Logistic Regression | <1 ms |
| Model Size | <1 MB |
| Peak Memory | <100 MB |

CPU-only evaluation.

---

# 16. Testing

### Unit Tests

- Metrics
- Threshold search
- Calibration
- Benchmark utilities

### Integration Tests

- End-to-end evaluation
- Batch evaluation
- Report generation

### Performance Tests

- Latency
- Throughput
- Memory usage
- Repeatability

---

# 17. Acceptance Criteria

- Complete evaluation executed.
- Metrics generated successfully.
- Benchmark completed.
- Threshold selected.
- Reports generated.
- Assignment metrics documented.

---

# 18. Definition of Done

- [ ] Evaluation pipeline implemented
- [ ] Benchmark suite completed
- [ ] Threshold optimization completed
- [ ] Error analysis completed
- [ ] Calibration evaluated
- [ ] Reports generated
- [ ] Performance targets verified
- [ ] Progress tracker updated

---

# 19. Deliverables

- Evaluation framework
- Benchmark suite
- Threshold optimization utilities
- Calibration analysis
- Error analysis report
- Assignment metrics report
- Production performance summary
