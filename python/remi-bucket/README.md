# The Bucket Exercise

Build a token bucket. You're rate-limiting requests to an API.
Implement a class:

 ```python
   bucket = TokenBucket(capacity=5, refill_per_sec=2)

   bucket.allow(cost=1)   # -> True  (4 left)
   bucket.allow(cost=2)   # -> True  (2 left)
   bucket.allow(cost=3)   # -> False (not enough; state unchanged)
   # ...time passes...
   bucket.allow(cost=3)   # -> True, if enough time refilled
 ```

Rules:

 - the bucket starts full;
 - allows spends if affordable, does nothing if not;
 - refill accrues continuously with wall-clock time and caps at
   capacity;
 - Don't use sleeps. Take now as an injectable parameter or a callable
   so it's testable.

Stretch goal: add time_until_available(cost) - how long until a
rejected request could be served.
