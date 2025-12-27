import pytest
from ttl_quota_cache import Cache
from ttl_quota_cache.clock import Clock


def test_put_and_get():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("user:123", {"name": "Alice"})
    result = cache.get("user:123")
    
    assert result == {"name": "Alice"}


def test_get_nonexistent_key():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    result = cache.get("missing")
    
    assert result is None


def test_ttl_expiration():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("key1", "value1")
    assert cache.get("key1") == "value1"
    
    clock.advance(61.0)
    
    result = cache.get("key1")
    assert result is None


def test_custom_ttl():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("short", "value1", ttl=10.0)
    cache.put("long", "value2", ttl=100.0)
    
    clock.advance(15.0)
    
    assert cache.get("short") is None
    assert cache.get("long") == "value2"


def test_overwrite_existing_key():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("key1", "old_value")
    cache.put("key1", "new_value")
    
    assert cache.get("key1") == "new_value"


def test_overwrite_extends_ttl():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("key1", "value1")
    clock.advance(50.0)
    
    cache.put("key1", "value2")
    clock.advance(50.0)
    
    assert cache.get("key1") == "value2"


def test_size_reflects_valid_entries():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=5, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1")
    cache.put("k2", "v2")
    cache.put("k3", "v3")
    
    assert cache.size() == 3
    
    clock.advance(61.0)
    
    assert cache.size() == 0


def test_delete_key():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("key1", "value1")
    success = cache.delete("key1")
    
    assert success is True
    assert cache.get("key1") is None
    assert cache.size() == 0


def test_delete_nonexistent_key():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    success = cache.delete("missing")
    
    assert success is False


def test_clear():
    clock = Clock(fixed_time=1_000_000)
    cache = Cache(capacity=3, default_ttl=60.0, clock=clock)
    
    cache.put("k1", "v1")
    cache.put("k2", "v2")
    cache.put("k3", "v3")
    
    cache.clear()
    
    assert cache.size() == 0
    assert cache.get("k1") is None

