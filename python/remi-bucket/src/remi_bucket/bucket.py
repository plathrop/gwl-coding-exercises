from typing import Callable
from datetime import datetime, timedelta, UTC
import sys


class TokenBucket:
    """
    A token bucket for rate limiting.

    The bucket starts full at CAPACITY and refills by REFILL tokens
    every interval defined by TokenBucket.REFILL_RATE.
    """

    _capacity: int
    _current: int
    _refill_count: int
    _initialized_at: datetime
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

        self._current += self._refill_count
        return self._current

    @current.setter
    def current(self, value):
        self._current = value

    def allow(self, cost: int) -> bool:
        if self.current >= cost:
            self.current -= cost
            return True
        return False


def main() -> int:
    return 0


if __name__ == "__main__":
    sys.exit(main())
