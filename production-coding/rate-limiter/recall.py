from typing import Dict, Deque
from collections import deque
from dataclasses import dataclass
from threading import Lock

@dataclass
class Request:
    user_id: str
    timestamp: float

@dataclass
class Response:
    allowed: bool
    retry_after: float

@dataclass
class TokenBucket:
    tokens: float
    last_refilled: float

@dataclass
class UserFixedWindow:
    window: int
    count: int

@dataclass
class UserSlidingWindow:
    start: int
    curr_count: int
    prev_count: int

@dataclass
class LeakyBucket:
    requests: Deque[float]
    last_leaked: float

class TokenBucketRateLimiter:
    def __init__(self, capacity: int, refill_rate: int):
        self.capacity = capacity
        self.refill_rate = refill_rate
        self.user_buckets: Dict[str, TokenBucket] = {}
        self.lock = Lock()

    def is_allowed(self, request: Request) -> Response:
        with self.lock:
            user_id = request.user_id
            timestamp = request.timestamp

            if user_id not in self.user_buckets:
                self.user_buckets[user_id] = TokenBucket(tokens=self.capacity, last_refilled=timestamp)

            user_bucket = self.user_buckets[user_id]
            elapsed = max(0, timestamp - user_bucket.last_refilled)
            user_bucket.tokens = min(self.capacity, user_bucket.tokens + elapsed * self.refill_rate)
            user_bucket.last_refilled = timestamp

            if user_bucket.tokens >= 1:
                user_bucket.tokens -= 1
                return Response(allowed=True, retry_after=0)

            retry_after = (1 - user_bucket.tokens) / self.refill_rate
            return Response(allowed=False, retry_after=retry_after)

class FixedWindowCounterRateLimiter:
    def __init__(self, window_size: int, max_requests: int):
        self.max_requests = max_requests
        self.window_size = window_size
        self.user_windows: Dict[str, UserFixedWindow] = {}
        self.lock = Lock()

    def is_allowed(self, request: Request) -> Response:
        with self.lock:
            user_id = request.user_id
            timestamp = request.timestamp

            if user_id not in self.user_windows:
                self.user_windows[user_id] = UserFixedWindow(window=0, count=0)

            user_window = self.user_windows[user_id]
            current_window = timestamp // self.window_size

            if user_window.window != current_window:
                user_window.window = current_window
                user_window.count = 0

            if user_window.count < self.max_requests:
                user_window.count += 1
                return Response(allowed=True, retry_after=0)

            retry_after = (current_window + 1) * self.window_size - timestamp
            return Response(allowed=False, retry_after=retry_after)

class SlidingWindowLogRateLimiter:
    def __init__(self, window_size: int, max_requests: int):
        self.max_requests = max_requests
        self.window_size = window_size
        self.user_windows: Dict[str, Deque[float]] = {}
        self.lock = Lock()

    def is_allowed(self, request: Request) -> Response:
        with self.lock:
            user_id = request.user_id
            timestamp = request.timestamp

            if user_id not in self.user_windows:
                self.user_windows[user_id] = deque()

            user_window = self.user_windows[user_id]

            while user_window and timestamp - user_window[0] >= self.window_size:
                user_window.popleft()

            if len(user_window) < self.max_requests:
                user_window.append(timestamp)
                return Response(allowed=True, retry_after=0)

            retry_after = user_window[0] + self.window_size - timestamp
            return Response(allowed=False, retry_after=retry_after)

class SlidingWindowCounterRateLimiter:
    def __init__(self, window_size: int, max_requests: int):
            self.max_requests = max_requests
            self.window_size = window_size
            self.user_windows: Dict[str, UserSlidingWindow] = {}
            self.lock = Lock()
    
    def is_allowed(self, request: Request) -> Response:
        with self.lock:
            user_id = request.user_id
            timestamp = request.timestamp

            if user_id not in self.user_windows:
                self.user_windows[user_id] = UserSlidingWindow(start=0, curr_count=0, prev_count=0)

            user_window = self.user_windows[user_id]

            curr_window_start = (timestamp // self.window_size) * self.window_size

            if curr_window_start != user_window.start:
                if user_window.start + self.window_size != curr_window_start:
                    user_window.prev_count = 0
                else:
                    user_window.prev_count = user_window.curr_count

                user_window.start = curr_window_start
                user_window.curr_count = 0

            elapsed = timestamp - curr_window_start
            weight = (self.window_size - elapsed) / self.window_size
            estimated_count = user_window.prev_count * weight + user_window.curr_count

            if estimated_count < self.max_requests:
                user_window.curr_count += 1
                return Response(allowed=True, retry_after=0)

            retry_after = self.window_size - elapsed
            return Response(allowed=False, retry_after=retry_after)

class LeakyBucketRateLimiter:
    def __init__(self, capacity: int, leak_rate: int):
        self.capacity = capacity
        self.leak_rate = leak_rate
        self.user_buckets: Dict[str, LeakyBucket] = {}
        self.lock = Lock()

    def is_allowed(self, request: Request) -> Response:
        with self.lock:
            user_id = request.user_id
            timestamp = request.timestamp

            if user_id not in self.user_buckets:
                self.user_buckets[user_id] = LeakyBucket(requests=deque(), last_leaked=timestamp)

            user_bucket = self.user_buckets[user_id]
            elapsed = max(0, timestamp - user_bucket.last_leaked)
            leaked = min(len(user_bucket.requests), int(elapsed * self.leak_rate))

            if leaked > 0:
                for _ in range(leaked):
                    user_bucket.requests.popleft()

                if not user_bucket.requests:
                    user_bucket.last_leaked = timestamp
                else:
                    user_bucket.last_leaked += (leaked / self.leak_rate)

            if len(user_bucket.requests) < self.capacity:
                user_bucket.requests.append(timestamp)
                return Response(allowed=True, retry_after=0)

            retry_after = max(0, (1 / self.leak_rate) - (timestamp - user_bucket.last_leaked))
            return Response(allowed=False, retry_after=retry_after)