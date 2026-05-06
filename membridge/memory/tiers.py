"""Definitions for heterogeneous memory tiers used by MemBridge."""

from dataclasses import dataclass


@dataclass(frozen=True)
class MemoryTier:
    """Represents a cache/memory tier (HBM, DRAM, or NVMe)."""

    name: str
    capacity_mb: int
