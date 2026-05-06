"""Prototype I/O backend classes for path-selection experiments."""


class PosixBackend:
    """Placeholder backend for buffered POSIX I/O via page cache."""

    name = "posix"


class ODirectBackend:
    """Placeholder backend for direct I/O bypassing page cache."""

    name = "odirect"


class GDSBackend:
    """Placeholder backend for future cuFile/GDS integration."""

    name = "gds"
