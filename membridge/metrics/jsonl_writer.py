"""JSONL writer used to emit experiment metrics and events."""

from __future__ import annotations

import json
from pathlib import Path


class JSONLMetricsWriter:
    """Appends one JSON object per line to a metrics file."""

    def __init__(self, output_file: str) -> None:
        self.output_file = Path(output_file)
        self.output_file.parent.mkdir(parents=True, exist_ok=True)

    def write_event(self, event: dict) -> None:
        with self.output_file.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(event) + "\n")
