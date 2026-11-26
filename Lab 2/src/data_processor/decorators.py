"""Decorators and bounded call history."""

from __future__ import annotations

from collections import deque
from collections.abc import Callable
from functools import wraps
from time import perf_counter
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

RECENT_CALLS: deque[str] = deque(maxlen=5)


def measure_time(func: Callable[P, R]) -> Callable[P, R]:
    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (perf_counter() - start) * 1000
        print(f"[time] {func.__name__}: {elapsed_ms:.3f} ms")
        return result

    return wrapper


def log_calls(label: str, show_result: bool = False) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorator(func: Callable[P, R]) -> Callable[P, R]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            result = func(*args, **kwargs)
            RECENT_CALLS.append(func.__name__)
            suffix = f" -> {result!r}" if show_result else ""
            print(f"[{label}] {func.__name__}{suffix}")
            return result

        return wrapper

    return decorator
