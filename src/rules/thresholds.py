from __future__ import annotations

from src.rules.config import RuleConfig


def classify_evidence(value: float, config: RuleConfig) -> str:
    """Classify a normalized contribution into an evidence band."""
    thresholds = config.evidence_thresholds
    if value <= thresholds["strong_real_max"]:
        return "strong_real"
    if value <= thresholds["weak_real_max"]:
        return "weak_real"
    if value <= thresholds["neutral_max"]:
        return "neutral"
    if value <= thresholds["weak_screen_max"]:
        return "weak_screen"
    return "strong_screen"


def is_screen_evidence(label: str) -> bool:
    """Return whether an evidence label supports screen recapture."""
    return label in {"weak_screen", "strong_screen"}


def is_real_evidence(label: str) -> bool:
    """Return whether an evidence label supports real-photo evidence."""
    return label in {"weak_real", "strong_real"}
