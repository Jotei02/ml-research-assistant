# timing.py
"""Per-stage wall-clock timings for one request.

    with collect() as t:        # in ask(): start a fresh record
        with stage("embed"):    # anywhere below it, same thread
            ...
    t  ->  {"embed": 0.12, ...} seconds, summed over repeated calls

Uses a ContextVar, so concurrent requests in eval threads don't mix. Outside collect(),
stage() is a no-op, so library code can be timed without caring who calls it.
"""

import time
from contextlib import contextmanager
from contextvars import ContextVar

_current: ContextVar[dict | None] = ContextVar("timings", default=None)


@contextmanager
def collect():
    record: dict[str, float] = {}
    token = _current.set(record)
    try:
        yield record
    finally:
        _current.reset(token)


@contextmanager
def stage(name: str):
    record = _current.get()
    if record is None:
        yield
        return
    t0 = time.perf_counter()
    try:
        yield
    finally:
        record[name] = round(record.get(name, 0.0) + time.perf_counter() - t0, 3)
