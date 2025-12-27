from typing import Optional


class Clock:
    def __init__(self, fixed_time: Optional[float] = None):
        self._fixed_time = fixed_time
    
    def now(self) -> float:
        if self._fixed_time is not None:
            return self._fixed_time
        import time
        return time.time()
    
    def advance(self, delta: float) -> None:
        if self._fixed_time is not None:
            self._fixed_time += delta

