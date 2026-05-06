"""Configuration loader helpers for YAML experiment files."""

from __future__ import annotations

from pathlib import Path


def load_yaml_config(path: Path) -> dict:
    """Load a YAML config file and return a dictionary."""

    import yaml

    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)
