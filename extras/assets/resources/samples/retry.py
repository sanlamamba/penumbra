import asyncio
import random
from dataclasses import dataclass
from typing import Awaitable, Callable, TypeVar

T = TypeVar("T")
MAX_DELAY = 8.0


@dataclass(frozen=True)
class Backoff:
    """How long to wait between attempts."""

    base: float = 0.2
    attempts: int = 5

    def delay(self, attempt: int) -> float:
        # wait longer each time, never in lockstep
        return float(min(MAX_DELAY, self.base * 2 ** attempt) * random.random())


async def with_retry(fn: Callable[[], Awaitable[T]], policy: Backoff = Backoff()) -> T:
    """Call fn until it succeeds or the policy runs out of attempts."""
    for attempt in range(policy.attempts):
        try:
            return await fn()
        except ConnectionError as err:
            if attempt == policy.attempts - 1:
                raise RuntimeError(f"gave up after {attempt + 1} tries") from err
            await asyncio.sleep(policy.delay(attempt))
    raise AssertionError("unreachable")
