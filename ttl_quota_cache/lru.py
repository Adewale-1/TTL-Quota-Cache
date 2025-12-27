from typing import Optional


class LRUTracker:
    def __init__(self):
        pass
    
    def access(self, key: str) -> None:
        raise NotImplementedError
    
    def remove(self, key: str) -> None:
        raise NotImplementedError
    
    def get_lru_key(self) -> Optional[str]:
        raise NotImplementedError
    
    def clear(self) -> None:
        raise NotImplementedError

