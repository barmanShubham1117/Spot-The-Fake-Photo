# AGENTS.md

## Purpose

This repository implements a lightweight, explainable computer vision system for distinguishing real photographs from screen recaptures. Agents should treat this as a specification-driven, modular project rather than a generic ML codebase.

## Project Context

Primary goals:
- Detect screen recapture artifacts using physics-inspired computer vision features.
- Keep the pipeline explainable, deterministic, and efficient.
- Favor handcrafted features and lightweight models over black-box deep learning.
- Optionally build a tiny live demo as a web page that uses the camera and shows live results.

Core project documents:
- [context/project-overview.md](context/project-overview.md)
- [context/architecture.md](context/architecture.md)
- [context/ai-workflow-rules.md](context/ai-workflow-rules.md)
- [context/code-standards.md](context/code-standards.md)
- [context/progress-tracker.md](context/progress-tracker.md)
- [context/feature-specification-documents](context/feature-specification-documents)

## Working Rules for Agents

1. Follow the specifications first.
   - Do not implement features by assumption.
   - Every change should be traceable to the relevant spec or architecture document.

2. Keep work incremental and scoped.
   - Work on one feature module at a time.
   - Implement one feature completely before moving to the next.
   - Prefer small, testable, vertically complete changes.

3. Preserve the architecture.
   - Keep preprocessing, feature extraction, rule logic, model logic, and evaluation separate.
   - Avoid mixing responsibilities in the same module.

4. Favor explainability.
   - Prefer physically meaningful features over opaque heuristics.
   - Every feature should have a clear rationale tied to a real artifact such as moiré, JPEG compression, glare, blur, or texture differences.

5. Keep behavior deterministic.
   - Given the same input, the output should remain the same.
   - Avoid hidden randomness or nondeterministic state.

## Development Order

Follow this order unless the task explicitly says otherwise:
1. Project infrastructure
2. Preprocessing pipeline
3. Frequency module
4. Moiré module
5. Texture module
6. Edge module
7. Blur module
8. JPEG module
9. Photometric module
10. Reflection module
11. Rule engine
12. Feature registry
13. Logistic regression
14. Confidence calibration
15. Prediction interface
16. Evaluation and benchmarking
17. Documentation

## Coding Standards

- Use Python 3.12+.
- Follow PEP 8 and PEP 257.
- Use type hints for all public functions and methods.
- Prefer pathlib, NumPy, OpenCV, SciPy, scikit-learn, and scikit-image.
- Use descriptive snake_case names for functions and variables.
- Use PascalCase for classes.
- Use UPPER_CASE for constants.
- Keep functions short and focused.
- Avoid global mutable state and hidden side effects.
- Prefer vectorized NumPy operations over slow Python loops where appropriate.

## Feature Module Expectations

Each feature module should:
- Accept image arrays as input.
- Validate dimensions and dtype safely.
- Avoid modifying the original image.
- Return deterministic outputs.
- Be independently testable and benchmarkable.
- Be documented with its physical rationale.

## Testing Expectations

Before considering work complete:
- Add or update tests for the implemented behavior.
- Verify the change with relevant unit or integration tests.
- Where applicable, include a simple benchmark or sanity check.

## Documentation Expectations

When implementing or changing functionality:
- Update relevant markdown documentation when behavior or interfaces change.
- Keep progress notes in [context/progress-tracker.md](context/progress-tracker.md) when meaningful work is completed.

## Git Workflow Expectations

Follow a conventional Git workflow while building this project:
- Work on feature-specific branches rather than committing directly to the main branch.
- Use descriptive branch names such as `feature/xxx`, `fix/xxx`, `docs/xxx`, or `chore/xxx`.
- Keep commits small, focused, and logically grouped.
- Commit at meaningful milestones, such as after completing a feature module, finishing tests, or updating documentation.
- Use clear commit messages in the imperative mood, for example: `feat: add frequency feature extractor`, `fix: resolve preprocessing shape bug`, or `docs: update agent instructions`.
- Avoid mixing unrelated changes in a single commit.
- Before merging or handing off work, ensure the branch is up to date with the current base branch and that the relevant tests or checks pass.
## Preferred Agent Behavior

When contributing to this repository, agents should:
- Read the relevant spec before editing code.
- Make the smallest change that addresses the root cause.
- Preserve compatibility with the existing feature pipeline.
- Keep output interpretable and aligned with the forensic objective of the project.
- If implementing the optional live demo, keep it as a thin UI over the existing inference pipeline rather than a separate, incompatible system.
