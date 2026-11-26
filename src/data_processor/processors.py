"""Operations over account collections."""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Callable, Iterable

from .data import Account

Predicate = Callable[[Account], bool]


def find_account(accounts: Iterable[Account], account_number: str) -> Account | None:
    """Linear search: O(n)."""
    return next((account for account in accounts if account.account_number == account_number), None)


def unique_account_types(accounts: Iterable[Account]) -> set[str]:
    """Set comprehension removes duplicate account types."""
    return {account.account_type for account in accounts}


def filter_accounts(accounts: Iterable[Account], predicate: Predicate) -> list[Account]:
    """Universal filtering function."""
    return [account for account in accounts if predicate(account)]


def sort_accounts(accounts: Iterable[Account], reverse: bool = False) -> list[Account]:
    """Sort by balance using lambda as sort key."""
    return sorted(accounts, key=lambda account: account.balance, reverse=reverse)


def group_by_type(accounts: Iterable[Account]) -> dict[str, list[Account]]:
    """Group accounts using defaultdict."""
    grouped: defaultdict[str, list[Account]] = defaultdict(list)
    for account in accounts:
        grouped[account.account_type].append(account)
    return dict(grouped)


def account_index(accounts: Iterable[Account]) -> dict[str, Account]:
    """Dict-index by account number."""
    return {account.account_number: account for account in accounts}


def count_accounts_by_type(accounts: Iterable[Account]) -> Counter[str]:
    return Counter(account.account_type for account in accounts)


def accounts_per_type(accounts: Iterable[Account]) -> dict[str, int]:
    """Dict comprehension with grouping."""
    return {
        account_type: len(members)
        for account_type, members in group_by_type(accounts).items()
    }
