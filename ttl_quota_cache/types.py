from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class CacheEntry:
    key: str
    value: Any
    expires_at: float
    
    def is_expired(self, current_time: float) -> bool:
        raise NotImplementedError

