# MemBridge

**MemBridge** is a research prototype repository for the paper concept:

> *MemBridge: Unifying GPU Direct Storage with Heterogeneous Caching via UVM*

The project provides a clean, extensible architecture for evaluating multi-tier GPU I/O caching and path selection strategies across storage and memory layers.

## Motivation

Modern GPU-centric data systems use multiple data movement paths (POSIX page cache, `O_DIRECT`, and GDS/cuFile) and multiple memory/storage tiers (HBM, DRAM/page cache, NVMe). These stacks are often evaluated independently, making it difficult to reason about end-to-end performance and consistency.

MemBridge aims to provide a unified prototype where researchers can:

- Model and compare heterogeneous caching tiers.
- Evaluate path-aware I/O strategies and migration behavior.
- Instrument experiments with reproducible configs and JSONL metrics.
- Rapidly test policy ideas before production-grade implementation.

## Architecture

MemBridge uses a Python runtime (PyTorch-enabled) with C++/CUDA extension points:

- **L1: GPU HBM/VRAM** (`membridge.memory`, `membridge.cache`)
- **L2: CPU DRAM / page cache** (`membridge.cache`, `membridge.io`)
- **L3: NVMe SSD** (`membridge.io`, `cpp/tools` benchmarks)

### Core components

- `membridge.runtime`: experiment lifecycle, orchestration.
- `membridge.memory`: abstract memory regions and migration hints.
- `membridge.cache`: tier metadata and cache containers.
- `membridge.io`: pluggable I/O backends (POSIX, O_DIRECT, GDS placeholder).
- `membridge.policy`: cache-aware path selection and prefetch policy hooks.
- `membridge.consistency`: coherence and eviction consistency contracts.
- `membridge.metrics`: JSONL metric writer and event schemas.
- `membridge.utils`: shared helpers (config loading, typing, logging).
- `cpp/`: low-level benchmark stubs and future CUDA/cuFile integration.

## Installation

### Prerequisites

- Python **3.10+**
- NVIDIA GPU + CUDA toolkit (optional for initial scaffolding)
- CMake 3.24+ (for C++ prototype build stubs)

### Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -r requirements.txt
pip install -e .
```

## Quick start

Run a dry-run prototype experiment:

```bash
python -m membridge.runtime.runner --config configs/default.yaml --dry-run
```

Run tests:

```bash
pytest -q
```

## Supported backends

Initial scaffold includes placeholders for:

- **POSIX/Page Cache** (`PosixBackend`)
- **O_DIRECT** (`ODirectBackend`, non-functional stub)
- **GDS/cuFile** (`GDSBackend`, non-functional stub)
- **UVM-style migration/prefetch** policy interfaces in Python runtime

These are architecture placeholders and intentionally avoid full kernel-driver integration at this stage.

## Limitations

- No production-grade cuFile/GDS data path implementation yet.
- No complete UVM runtime; currently modeled as policy abstractions and event hooks.
- Benchmark and simulation logic is intentionally minimal to favor clean extensibility.
- C++/CUDA modules are scaffolded but not performance-optimized.

## Repository layout

```text
MemBridge/
├── README.md
├── CMakeLists.txt
├── setup.py
├── requirements.txt
├── configs/
├── membridge/
│   ├── runtime/
│   ├── memory/
│   ├── cache/
│   ├── io/
│   ├── policy/
│   ├── consistency/
│   ├── metrics/
│   └── utils/
├── cpp/
│   ├── include/
│   ├── src/
│   └── tools/
├── workloads/
├── scripts/
├── experiments/
├── tests/
└── docs/
```
