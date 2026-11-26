"""Benchmark linear lookup against dict lookup."""

from __future__ import annotations

import random
from timeit import timeit

from .data import ACCOUNT_TYPES, Account

SIZES: tuple[int, ...] = (1_000, 10_000, 100_000)
LOOKUPS = 50


def make_accounts(count: int, seed: int = 42) -> list[Account]:
    rng = random.Random(seed)
    return [
        Account(
            name=f"Клієнт-{i:06d}",
            account_number=f"UA-{i:06d}",
            balance=float(rng.randint(-10_000, 150_000)),
            account_type=ACCOUNT_TYPES[i % len(ACCOUNT_TYPES)],
        )
        for i in range(count)
    ]


def find_linear(accounts: list[Account], number: str) -> Account | None:
    for account in accounts:
        if account.account_number == number:
            return account
    return None


def run(sizes: tuple[int, ...] = SIZES, lookups: int = LOOKUPS) -> list[tuple[int, float, float, float]]:
    rows: list[tuple[int, float, float, float]] = []
    for size in sizes:
        accounts = make_accounts(size)
        index = {account.account_number: account for account in accounts}
        rng = random.Random(7)
        targets = [accounts[rng.randrange(size)].account_number for _ in range(lookups)]

        list_seconds = timeit(
            lambda: [find_linear(accounts, target) for target in targets],
            number=1,
        ) / lookups
        dict_seconds = timeit(
            lambda: [index.get(target) for target in targets],
            number=1,
        ) / lookups
        rows.append((size, list_seconds * 1_000_000, dict_seconds * 1_000_000,
                     list_seconds / dict_seconds))
    return rows


def format_table(rows: list[tuple[int, float, float, float]]) -> str:
    lines = [
        f"{'records':>9} {'list, µs':>12} {'dict, µs':>12} {'speedup':>10}",
        "-" * 46,
    ]
    lines.extend(
        f"{size:>9,} {list_us:>12.2f} {dict_us:>12.3f} {speedup:>9.1f}x"
        for size, list_us, dict_us, speedup in rows
    )
    return "\n".join(lines)
