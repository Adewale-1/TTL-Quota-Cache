from typing import Any, Optional
from .types import CacheEntry
from .lru import LRUTracker
from .clock import Clock


class Cache:
    def __init__(self, capacity: int, default_ttl: float, clock: Optional[Clock] = None):
        self.capacity = capacity
        self.default_ttl = default_ttl
        self.clock = clock if clock is not None else Clock()
    
    def get(self, key: str) -> Optional[Any]:
        raise NotImplementedError
    
    def put(self, key: str, value: Any, ttl: Optional[float] = None) -> None:
        raise NotImplementedError
    
    def delete(self, key: str) -> bool:
        raise NotImplementedError
    
    def size(self) -> int:
        raise NotImplementedError
    
    def clear(self) -> None:
        raise NotImplementedError

