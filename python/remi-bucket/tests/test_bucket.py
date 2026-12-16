from typing import Iterator, Callable
from collections.abc import Sequence
from datetime import datetime, timedelta, UTC

from remi_bucket.bucket import TokenBucket


class FakeClock:
    def __init__(self, start: datetime) -> None:
        self._now = start

    def __call__(self) -> datetime:
        return self._now

    def advance(self, delta: timedelta) -> None:
        self._now += delta


def test_bucket_sequence() -> None:
    clock: Callable[[], datetime] = FakeClock(datetime.now(UTC))
    bucket: TokenBucket = TokenBucket(capacity=5, refill_count=2, clock=clock)

    assert bucket.allow(1) is True
    assert bucket.allow(2) is True
    assert bucket.allow(3) is False

    clock.advance(bucket.REFILL_RATE + timedelta(seconds=1))
    assert bucket.allow(3) is True
