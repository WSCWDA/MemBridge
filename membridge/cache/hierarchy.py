"""Lightweight cache hierarchy model for research experiments."""

from dataclasses import dataclass

from membridge.memory import MemoryTier


@dataclass
class CacheHierarchy:
    """Tracks available tiers and basic registration behavior."""

    l1: MemoryTier
    l2: MemoryTier
    l3: MemoryTier
