from __future__ import annotations

import json
from pathlib import Path

from src.features.registry import FeatureRegistry
from src.utils.config import load_config
from src.utils.logging_utils import get_logger
import predict


def test_load_config_reads_default_config() -> None:
    config = load_config()

    assert config["project_name"] == "spot-the-fake-photo"
    assert config["image_size"] > 0
    assert isinstance(config["log_level"], str)


def test_get_logger_returns_logger_with_expected_name() -> None:
    logger = get_logger("foundation-test")

    assert logger.name == "foundation-test"
    assert logger.level == 20


def test_feature_registry_registers_and_lists_features() -> None:
    registry = FeatureRegistry()
    registry.register("frequency", "Frequency-domain analysis", "FFT")

    assert registry.list_features() == ["frequency"]
    assert registry.get_description("frequency") == "Frequency-domain analysis"
    assert registry.get_prefix("frequency") == "FFT"


def test_predict_cli_outputs_placeholder_result(capsys) -> None:
    exit_code = predict.main(["dummy-image.jpg"])
    captured = capsys.readouterr()

    assert exit_code == 0
    payload = json.loads(captured.out)
    assert payload["status"] == "ok"
    assert payload["prediction"] == "placeholder"
    assert payload["input_path"] == "dummy-image.jpg"
