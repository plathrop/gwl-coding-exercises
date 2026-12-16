from math import ceil
from typing import Callable
from datetime import datetime, timedelta, UTC
import sys


class InsufficientCapacity(Exception):
    """
    Raised when a bucket has insufficient total capacity to
    satisfy a request.
    """


class TokenBucket:
    """
    A token bucket for rate limiting.

    The bucket starts full at CAPACITY and refills by REFILL tokens
    every interval defined by TokenBucket.REFILL_RATE.
    """

    _capacity: int
    _current: int
    _initialized_at: datetime
    _refill_count: int
    _refilled_at: datetime
    _clock: Callable[[], datetime]

    # How often the refill ticks
    REFILL_RATE = timedelta(seconds=1)

    def __init__(
        self,
        capacity: int = 10,
        refill_count: int = 1,
        clock: Callable[[], datetime] = lambda: datetime.now(UTC),
    ):
        self._capacity = capacity
        self._current: int = capacity
        self._refill_count = refill_count
        self._clock = clock

        self._initialized_at = self._clock()
        self._refilled_at: datetime = self._initialized_at

    @property
    def current(self) -> int:
        refill_time = self._refilled_at + self.REFILL_RATE
        if self._clock() < refill_time:
            return self._current

        # How long since the last refill?
        elapsed = (self._clock() - self._refilled_at) // self.REFILL_RATE

        if elapsed:
            self._current = min(
                self._capacity, self._current + elapsed * self._refill_count
            )
        self._refilled_at += elapsed * self.REFILL_RATE
        return self._current

    @current.setter
    def current(self, value: int):
        self._current = value

    def allow(self, cost: int) -> bool:
        if cost > self._capacity:
            raise InsufficientCapacity(
                f"Bucket capacity {self._capacity} is below {cost}"
            )
        if self.current >= cost:
            self.current -= cost
            return True
        return False

    def time_until_allowed(self, cost: int) -> timedelta:
        # Request can never be allowed.
        if cost > self._capacity:
            raise InsufficientCapacity(
                f"Bucket capacity {self._capacity} is below {cost}"
            )

        # Request is allowable now.
        if cost <= self.current:
            return timedelta(seconds=0)

        print(f"current: {self.current}")
        cost_delta = cost - self.current
        print(f"cost_delta: {cost_delta}")
        intervals = ceil(cost_delta / self._refill_count)
        print(f"intervals: {intervals}")
        delta = intervals * self.REFILL_RATE
        print(f"time delta: {delta}")
        return delta
