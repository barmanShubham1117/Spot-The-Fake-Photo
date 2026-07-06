from __future__ import annotations

from typing import Dict, List, Optional, Tuple


class FeatureRegistry:
    """A minimal registry for feature modules."""

    def __init__(self) -> None:
        self._features: Dict[str, tuple[str, str]] = {}

    def register(self, name: str, description: str, prefix: str) -> None:
        """Register a feature module with metadata."""
        self._features[name] = (description, prefix)

    def list_features(self) -> List[str]:
        """Return all registered feature names."""
        return sorted(self._features)

    def get_description(self, name: str) -> str:
        """Return the description for a registered feature."""
        return self._features[name][0]

    def get_prefix(self, name: str) -> str:
        """Return the feature prefix for a registered feature."""
        return self._features[name][1]

    def is_registered(self, name: str) -> bool:
        """Return True if the feature module is registered."""
        return name in self._features

    def get_module_by_prefix(self, prefix: str) -> Optional[str]:
        """Return the module name for a given feature prefix."""
        for module_name, (_, module_prefix) in self._features.items():
            if module_prefix == prefix:
                return module_name
        return None
