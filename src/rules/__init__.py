"""Explainable deterministic rule engine."""

from src.rules.engine import RuleEngineResult, evaluate
from src.rules.explanation import generate_explanation
from src.rules.scorer import score_module

__all__ = ["RuleEngineResult", "evaluate", "generate_explanation", "score_module"]
