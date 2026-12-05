from __future__ import annotations

import threading
import time
from collections import defaultdict, deque


class AttemptLimiter:
    """In-memory sliding-window counter; sufficient for a single Waitress process."""

    def __init__(self) -> None:
        self._attempts: dict[str, deque[float]] = defaultdict(deque)
        self._lock = threading.Lock()

    def _prune(self, key: str, window: int, now: float) -> deque[float]:
        attempts = self._attempts[key]
        while attempts and now - attempts[0] > window:
            attempts.popleft()
        return attempts

    def is_blocked(self, key: str, limit: int, window: int) -> bool:
        with self._lock:
            return len(self._prune(key, window, time.monotonic())) >= limit

    def record(self, key: str, window: int) -> None:
        with self._lock:
            now = time.monotonic()
            self._prune(key, window, now).append(now)

    def reset(self, key: str) -> None:
        with self._lock:
            self._attempts.pop(key, None)
