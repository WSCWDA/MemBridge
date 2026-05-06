from membridge.cache import CacheHierarchy
from membridge.consistency import ConsistencyModel
from membridge.io import GDSBackend, ODirectBackend, PosixBackend
from membridge.memory import MemoryTier
from membridge.policy import PathSelectionPolicy
from membridge.runtime import RuntimeConfig, RuntimeRunner


def test_import_and_basic_instantiation() -> None:
    l1 = MemoryTier("gpu_hbm", 256)
    l2 = MemoryTier("cpu_dram_page_cache", 2048)
    l3 = MemoryTier("nvme", 16384)
    hierarchy = CacheHierarchy(l1=l1, l2=l2, l3=l3)

    assert hierarchy.l1.name == "gpu_hbm"
    assert PosixBackend.name == "posix"
    assert ODirectBackend.name == "odirect"
    assert GDSBackend.name == "gds"
    assert PathSelectionPolicy().mode == "cache_aware"
    assert ConsistencyModel().strategy

    runner = RuntimeRunner(RuntimeConfig(raw={"metrics": {"file": "experiments/out/test.jsonl"}}))
    runner.run(dry_run=True)
