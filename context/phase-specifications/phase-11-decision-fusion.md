# Phase 11 — Decision Fusion

> **Phase ID:** P11  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Implement the **Decision Fusion** layer that combines the explainable Rule Engine score with the Logistic Regression probability into a single calibrated prediction suitable for production inference.

This phase completes the inference architecture defined in **Chapter 10 – Feature Fusion, Rule Engine & Logistic Regression Interface**.

---

# 2. Objectives

By the end of this phase:

- Rule Engine and ML outputs are fused.
- Confidence estimation is implemented.
- Final probability is calibrated.
- Decision thresholds are configurable.
- The fusion layer is deterministic, explainable, and benchmarked.

---

# 3. Scope

## In Scope

- Rule/ML score fusion
- Confidence estimation
- Score disagreement analysis
- Probability calibration
- Threshold management
- Decision object
- Explainability aggregation
- Configuration-driven behavior
- Unit, integration, and performance tests

## Out of Scope

- Feature extraction
- Rule Engine implementation
- Model training
- CLI
- Web UI

---

# 4. Dependencies

Required:

- Phases 01–10 complete
- Unified Feature Engine
- Rule Engine
- Logistic Regression model

---

# 5. Directory Structure

```text
src/fusion/
├── __init__.py
├── engine.py
├── calibrator.py
├── confidence.py
├── thresholds.py
├── aggregator.py
├── decision.py
├── config.py
└── exceptions.py

tests/fusion/
```

---

# 6. Processing Pipeline

```text
UnifiedFeatureVector
        │
        ├─────────────┐
        ▼             ▼
 Rule Engine    Logistic Regression
        │             │
        └──────┬──────┘
               ▼
      Score Validation
               ▼
      Confidence Estimation
               ▼
      Probability Fusion
               ▼
      Decision Threshold
               ▼
      DecisionResult
```

---

# 7. Responsibilities

The fusion engine shall:

- Combine rule and ML scores.
- Detect score disagreement.
- Estimate confidence.
- Produce a calibrated probability.
- Preserve explainability metadata.
- Remain deterministic.

---

# 8. Fusion Strategy

Default weighted fusion:

```text
final_probability =
α × ml_score +
(1-α) × rule_score
```

Default:

```text
α = 0.60
```

Weights must be configurable.

---

# 9. Confidence Estimation

Inputs:

- Rule score
- ML score
- Absolute disagreement
- Feature completeness
- Validation warnings

Suggested confidence bands:

| Confidence | Range |
|------------|------:|
| High | ≥0.90 |
| Medium | 0.70–0.89 |
| Low | <0.70 |

Confidence decreases when disagreement increases.

---

# 10. Threshold Management

Default operating threshold:

```text
P(Screen) ≥ 0.50
```

Thresholds must be configurable and versioned.

Support evaluation of alternative thresholds using validation data.

---

# 11. Public Interfaces

```python
fuse(
    rule_result: RuleEngineResult,
    ml_probability: float
) -> DecisionResult

estimate_confidence(...)

calibrate_probability(...)
```

---

# 12. Data Contracts

## DecisionResult

Contains:

- final_probability
- rule_score
- ml_score
- confidence
- predicted_label
- explanation
- metadata

Probability:

```text
0.0 = Real Photo
1.0 = Screen Recapture
```

---

# 13. Explainability

The final decision must retain:

- Rule Engine explanation
- Top contributing modules
- Top contributing features
- ML probability
- Agreement summary

Example:

```text
Prediction: Screen

Probability: 0.94

Confidence: High

Agreement: 96%

Top Evidence:
✓ Strong Moiré
✓ High FFT periodicity
✓ JPEG recompression
```

---

# 14. Configuration

Suggested files:

```text
configs/
├── fusion.yaml
├── confidence.yaml
└── thresholds.yaml
```

No hardcoded fusion parameters.

---

# 15. Debug Outputs

Development mode should generate:

- Rule vs ML comparison
- Confidence calculation trace
- Threshold evaluation
- Final decision summary
- Calibration statistics

Disabled in production.

---

# 16. Performance Targets

| Component | Target |
|-----------|-------:|
| Score Fusion | <1 ms |
| Confidence | <1 ms |
| Calibration | <1 ms |
| Total Module | <3 ms |

CPU only.

---

# 17. Testing

### Unit Tests

- Fusion formula
- Confidence estimation
- Threshold logic
- Calibration
- Deterministic output

### Integration Tests

- Rule Engine integration
- ML integration
- End-to-end decision generation

### Performance Tests

- Latency
- Memory usage

---

# 18. Acceptance Criteria

- Rule and ML outputs fused successfully.
- Confidence generated.
- Probability calibrated.
- Configurable thresholds supported.
- Tests pass.
- Performance targets met.

---

# 19. Definition of Done

- [ ] Fusion engine implemented
- [ ] Confidence estimator implemented
- [ ] Calibration implemented
- [ ] DecisionResult implemented
- [ ] Configuration integrated
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] Benchmark completed
- [ ] Progress tracker updated

---

# 20. Deliverables

- Decision Fusion engine
- Confidence estimation framework
- Probability calibration module
- DecisionResult contract
- Automated test suite
- Benchmark report
- Production-ready interface for Phase 12 (`predict.py`)
