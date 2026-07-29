# security/rate_limit.py
import time
from collections import defaultdict
from typing import Callable

from fastapi import Request, HTTPException

class SimpleRateLimiter:
    """Inâ€‘memory slidingâ€‘window rate limiter."""
    def __init__(self, limit: int = 60, window: int = 60):
        self.limit = limit
        self.window = window
        self.records: dict[str, list] = defaultdict(list)

    def _clean_old(self, now: float):
        cutoff = now - self.window
        for ip, timestamps in list(self.records.items()):
            self.records[ip] = [t for t in timestamps if t > cutoff]
            if not self.records[ip]:
                del self.records[ip]

    def is_allowed(self, ip: str) -> bool:
        now = time.time()
        self._clean_old(now)
        self.records[ip].append(now)
        return len(self.records[ip]) <= self.limit

    def __call__(self, handler: Callable):
        async def middleware(request: Request, call_next):
            client_ip = request.client.host if request.client else "unknown"
            if not self.is_allowed(client_ip):
                raise HTTPException(
                    status_code=429,
                    detail="Rate limit exceeded â€“ please try again later.",
                )
            response = await call_next(request)
            return response
        return middleware

rate_limiter = SimpleRateLimiter(limit=60, window=60)
RateLimitMiddleware = rate_limiter
