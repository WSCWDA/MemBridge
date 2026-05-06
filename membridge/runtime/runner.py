"""Experiment runtime entrypoints and orchestration scaffolding."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

from membridge.metrics.jsonl_writer import JSONLMetricsWriter
from membridge.utils.config import load_yaml_config


@dataclass
class RuntimeConfig:
    """Runtime configuration wrapper around parsed YAML config."""

    raw: dict


class RuntimeRunner:
    """Coordinates component initialization and dry-run execution flow."""

    def __init__(self, config: RuntimeConfig) -> None:
        self.config = config

    def run(self, dry_run: bool = False) -> None:
        writer = JSONLMetricsWriter(self.config.raw["metrics"]["file"])
        writer.write_event({"event": "runtime_start", "dry_run": dry_run})


def main() -> None:
    """CLI for launching a MemBridge prototype run."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    cfg = load_yaml_config(args.config)
    runner = RuntimeRunner(RuntimeConfig(raw=cfg))
    runner.run(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
