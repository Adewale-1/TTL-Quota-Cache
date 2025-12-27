import pytest
from ttl_quota_cache import Cache
from ttl_quota_cache.clock import Clock


def test_capacity_one():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=1, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1")
    assert cache.get("k1") == "v1"
    
    cache.put("k2", "v2")
    
    assert cache.get("k1") is None
    assert cache.get("k2") == "v2"
    assert cache.size() == 1


def test_zero_ttl():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("key1", "value1", ttl=0.0)
    
    result = cache.get("key1")
    assert result is None


def test_negative_ttl():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("key1", "value1", ttl=-10.0)
    
    result = cache.get("key1")
    assert result is None


def test_none_value():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("key1", None)
    
    result = cache.get("key1")
    assert result is None
    assert cache.size() == 1


def test_various_value_types():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=10, default_ttl=60.0, clock=clock)
    
    cache.put("int", 42)
    cache.put("float", 3.14)
    cache.put("string", "hello")
    cache.put("list", [1, 2, 3])
    cache.put("dict", {"a": 1})
    cache.put("bool", True)
    
    assert cache.get("int") == 42
    assert cache.get("float") == 3.14
    assert cache.get("string") == "hello"
    assert cache.get("list") == [1, 2, 3]
    assert cache.get("dict") == {"a": 1}
    assert cache.get("bool") is True


def test_empty_string_key():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("", "empty_key_value")
    
    assert cache.get("") == "empty_key_value"


def test_mixed_expiration_and_eviction():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1", ttl=20.0)
    cache.put("k2", "v2", ttl=100.0)
    cache.put("k3", "v3", ttl=100.0)
    
    clock.advance(25.0)
    
    assert cache.get("k1") is None
    assert cache.size() == 2
    
    cache.put("k4", "v4")
    cache.put("k5", "v5")
    
    assert cache.size() == 3
    assert cache.get("k2") is None
    assert cache.get("k3") == "v3"
    assert cache.get("k4") == "v4"
    assert cache.get("k5") == "v5"


def test_rapid_puts_same_key():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    for i in range(100):
        cache.put("same_key", f"value_{i}")
    
    assert cache.size() == 1
    assert cache.get("same_key") == "value_99"


def test_get_expired_key_returns_none():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=5, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1", ttl=10.0)
    cache.put("k2", "v2", ttl=20.0)
    cache.put("k3", "v3", ttl=30.0)
    
    clock.advance(25.0)
    
    assert cache.get("k1") is None
    assert cache.get("k2") is None
    assert cache.get("k3") == "v3"

