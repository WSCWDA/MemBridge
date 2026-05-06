"""Policy scaffolding for tier-aware path selection."""

from dataclasses import dataclass


@dataclass
class PathSelectionPolicy:
    """Captures policy mode names for runtime wiring."""

    mode: str = "cache_aware"
