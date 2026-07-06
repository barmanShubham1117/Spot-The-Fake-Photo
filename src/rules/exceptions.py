from __future__ import annotations


class RuleEngineError(Exception):
    """Base exception for rule-engine failures."""


class RuleConfigError(RuleEngineError):
    """Raised when rule configuration is missing or invalid."""
