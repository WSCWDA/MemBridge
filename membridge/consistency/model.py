"""Consistency placeholder objects for eviction/migration reasoning."""

from dataclasses import dataclass


@dataclass
class ConsistencyModel:
    """Names the consistency strategy used in experiments."""

    strategy: str = "writeback_eventual"
