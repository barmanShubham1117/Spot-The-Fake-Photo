from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml

from src.rules.exceptions import RuleConfigError

CONFIG_DIR = Path(__file__).resolve().parents[2] / "configs"


@dataclass(frozen=True)
class RuleConfig:
    """External rule configuration used by the deterministic rule engine."""

    module_weights: dict[str, float]
    feature_prefix_weights: dict[str, float]
    evidence_thresholds: dict[str, float]
    decision_threshold: float
    top_feature_count: int
    top_module_count: int
    defaults: dict[str, float]
    module_prefixes: dict[str, tuple[str, ...]]
    feature_directions: dict[str, str]


def _load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise RuleConfigError(f"Rule configuration file is missing: {path}")
    with path.open("r", encoding="utf-8") as handle:
        payload = yaml.safe_load(handle) or {}
    if not isinstance(payload, dict):
        raise RuleConfigError(f"Rule configuration must be a mapping: {path}")
    return payload


@lru_cache(maxsize=4)
def load_rule_config(config_dir: str | Path | None = None) -> RuleConfig:
    """Load rule, weight, and threshold configuration from YAML files."""
    root = Path(config_dir) if config_dir is not None else CONFIG_DIR
    rules = _load_yaml(root / "rules.yaml")
    weights = _load_yaml(root / "weights.yaml")
    thresholds = _load_yaml(root / "thresholds.yaml")

    module_prefixes = {
        str(module): tuple(str(prefix) for prefix in prefixes)
        for module, prefixes in rules.get("module_prefixes", {}).items()
    }
    config = RuleConfig(
        module_weights={
            str(module): float(weight)
            for module, weight in weights.get("module_weights", {}).items()
        },
        feature_prefix_weights={
            str(prefix): float(weight)
            for prefix, weight in weights.get("feature_prefix_weights", {}).items()
        },
        evidence_thresholds={
            str(name): float(value)
            for name, value in thresholds.get("evidence_thresholds", {}).items()
        },
        decision_threshold=float(thresholds.get("decision_threshold", 0.5)),
        top_feature_count=int(thresholds.get("top_feature_count", 5)),
        top_module_count=int(thresholds.get("top_module_count", 4)),
        defaults={
            str(name): float(value)
            for name, value in rules.get("defaults", {}).items()
        },
        module_prefixes=module_prefixes,
        feature_directions={
            str(name): str(direction)
            for name, direction in rules.get("feature_directions", {}).items()
        },
    )
    _validate_config(config)
    return config


def _validate_config(config: RuleConfig) -> None:
    required_thresholds = {
        "strong_real_max",
        "weak_real_max",
        "neutral_max",
        "weak_screen_max",
    }
    if set(config.evidence_thresholds) < required_thresholds:
        raise RuleConfigError("Evidence thresholds are incomplete.")
    if not config.module_weights:
        raise RuleConfigError("Module weights are required.")
    if not config.module_prefixes:
        raise RuleConfigError("Module prefix mapping is required.")
