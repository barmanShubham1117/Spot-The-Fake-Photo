# Phase 09 — Rule Engine

> **Phase ID:** P09  
> **Version:** 1.0  
> **Status:** Planned

---

# 1. Goal

Implement the explainable **Rule Engine** that converts the unified handcrafted feature vector into an interpretable rule-based probability and evidence summary.

This phase implements the rule-based decision system defined in **Chapter 10 – Feature Fusion, Rule Engine & Logistic Regression Interface**.

---

# 2. Objectives

By the end of this phase:

- Rule-based scoring is implemented.
- Module-level evidence aggregation is available.
- Human-readable explanations are generated.
- Rule scores are deterministic and reproducible.
- Rule Engine integrates with the Unified Feature Engine.

---

# 3. Scope

## In Scope

- Rule Engine implementation
- Module weighting
- Feature weighting
- Evidence accumulation
- Threshold evaluation
- Explanation generation
- Rule score calculation
- Configuration-driven rules
- Unit, integration and performance tests

## Out of Scope

- Logistic Regression
- Confidence calibration
- Final probability fusion
- CLI output

---

# 4. Dependencies

Required:

- Phases 01–08 complete
- Unified Feature Engine
- Feature Registry
- Chapter 10 specification

---

# 5. Directory Structure

```text
src/rules/
├── __init__.py
├── engine.py
├── scorer.py
├── evaluator.py
├── weights.py
├── thresholds.py
├── evidence.py
├── explanation.py
├── config.py
└── exceptions.py

tests/rules/
```

---

# 6. Processing Pipeline

```text
UnifiedFeatureVector
        ↓
Validation
        ↓
Module Scoring
        ↓
Evidence Aggregation
        ↓
Rule Score
        ↓
Explanation
        ↓
RuleEngineResult
```

---

# 7. Responsibilities

The Rule Engine shall:

- Consume only normalized handcrafted features.
- Never access raw images.
- Apply configurable feature and module weights.
- Aggregate evidence deterministically.
- Produce an explainable rule score.
- Record supporting and opposing evidence.
- Remain fully independent of machine learning.

---

# 8. Module Weights

Default configuration:

| Module | Initial Weight |
|---------|---------------:|
| Frequency | 0.22 |
| Moiré | 0.20 |
| Texture | 0.15 |
| Spatial | 0.18 |
| JPEG | 0.10 |
| Photometric | 0.07 |
| Reflection | 0.08 |

Weights must be loaded from configuration.

---

# 9. Public Interfaces

```python
evaluate(features: UnifiedFeatureVector) -> RuleEngineResult

score_module(module_name: str, features: list) -> float

generate_explanation(result: RuleEngineResult) -> dict
```

---

# 10. Data Contracts

## RuleEngineResult

Contains:

- rule_score
- module_scores
- supporting_features
- opposing_features
- explanation
- metadata

Rule score range:

```text
0.0 = Real Photo
1.0 = Screen Recapture
```

---

# 11. Rule Evaluation

Each feature contributes:

- Positive evidence
- Negative evidence
- Neutral evidence

Module scores are aggregated into the overall rule score.

Missing or invalid features:

- Use configured defaults.
- Reduce confidence metadata.
- Continue execution.

---

# 12. Explainability

The engine must produce:

- Top contributing modules
- Top positive features
- Top negative features
- Triggered thresholds
- Evidence summary

Example:

```text
Prediction: Screen

Evidence:
✓ Strong periodic FFT peaks
✓ High Moiré energy
✓ Elevated JPEG blockiness
✓ Large specular reflection
```

---

# 13. Configuration

Rules must be externalized.

Suggested files:

```text
configs/
├── rules.yaml
├── weights.yaml
└── thresholds.yaml
```

No hardcoded thresholds.

---

# 14. Debug Outputs

Development mode should generate:

- Module score breakdown
- Feature contribution table
- Rule trace
- Triggered thresholds
- Weight summary

Disabled during production inference.

---

# 15. Performance Targets

| Component | Target |
|-----------|-------:|
| Validation | <1 ms |
| Rule Evaluation | <1 ms |
| Explanation | <1 ms |
| Total Rule Engine | <3 ms |

CPU only.

---

# 16. Testing

### Unit Tests

- Weight loading
- Threshold evaluation
- Module scoring
- Evidence generation
- Explanation formatting
- Deterministic output

### Integration Tests

- Unified Feature Engine integration
- Registry compatibility
- Configuration loading

### Performance Tests

- Latency
- Memory usage
- Deterministic execution

---

# 17. Acceptance Criteria

- Rule Engine implemented.
- Configurable weights supported.
- Explanations generated.
- Deterministic scoring.
- Tests pass.
- Benchmarks meet targets.

---

# 18. Definition of Done

- [ ] Rule Engine implemented
- [ ] Module scorer implemented
- [ ] Evidence generator implemented
- [ ] Explanation generator implemented
- [ ] Configuration integrated
- [ ] Unit tests passing
- [ ] Integration tests passing
- [ ] Performance benchmark completed
- [ ] Progress tracker updated

---

# 19. Deliverables

- Rule Engine
- RuleEngineResult
- Evidence generation framework
- Explainability utilities
- Configuration-driven scoring
- Automated test suite
- Benchmark report
- Production-ready interface for Phase 10 (Machine Learning Pipeline)
