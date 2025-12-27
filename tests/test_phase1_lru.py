import pytest
from ttl_quota_cache import Cache
from ttl_quota_cache.clock import Clock


def test_capacity_enforcement():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1")
    cache.put("k2", "v2")
    cache.put("k3", "v3")
    
    assert cache.size() == 3
    
    cache.put("k4", "v4")
    
    assert cache.size() == 3


def test_lru_eviction_on_put():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1")
    cache.put("k2", "v2")
    cache.put("k3", "v3")
    
    cache.put("k4", "v4")
    
    assert cache.get("k1") is None
    assert cache.get("k2") == "v2"
    assert cache.get("k3") == "v3"
    assert cache.get("k4") == "v4"


def test_get_updates_lru():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1")
    cache.put("k2", "v2")
    cache.put("k3", "v3")
    
    cache.get("k1")
    
    cache.put("k4", "v4")
    
    assert cache.get("k1") == "v1"
    assert cache.get("k2") is None


def test_put_existing_updates_lru():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1")
    cache.put("k2", "v2")
    cache.put("k3", "v3")
    
    cache.put("k1", "v1_updated")
    
    cache.put("k4", "v4")
    
    assert cache.get("k1") == "v1_updated"
    assert cache.get("k2") is None


def test_expired_entries_dont_block_capacity():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=2, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1", ttl=10.0)
    cache.put("k2", "v2")
    
    assert cache.size() == 2
    
    clock.advance(15.0)
    
    cache.put("k3", "v3")
    cache.put("k4", "v4")
    
    assert cache.size() == 2
    assert cache.get("k1") is None
    assert cache.get("k3") == "v3"
    assert cache.get("k4") == "v4"


def test_delete_affects_lru():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1")
    cache.put("k2", "v2")
    cache.put("k3", "v3")
    
    cache.delete("k1")
    
    cache.put("k4", "v4")
    
    assert cache.size() == 3
    assert cache.get("k2") == "v2"
    assert cache.get("k3") == "v3"
    assert cache.get("k4") == "v4"


def test_many_operations_performance():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=1000, default_ttl=10_000.0, clock=clock)
    
    for i in range(2000):
        cache.put(f"key_{i}", f"value_{i}")
    
    assert cache.size() == 1000
    
    for i in range(1000, 2000):
        assert cache.get(f"key_{i}") == f"value_{i}"
    
    for i in range(0, 1000):
        assert cache.get(f"key_{i}") is None

