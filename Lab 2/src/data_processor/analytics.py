"""Aggregations and higher-order account operations."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from statistics import mean

from .data import Account
from .decorators import log_calls, measure_time
from .processors import account_index, filter_accounts, group_by_type, unique_account_types

BalanceFilter = Callable[[Account], bool]
AccountPredicate = Callable[[Account], bool]


def sum_balances(*balances: float) -> float:
    return sum(balances)


def make_account(**fields: object) -> Account:
    return Account(
        name=str(fields["name"]),
        account_number=str(fields["account_number"]),
        balance=float(fields["balance"]),
        account_type=str(fields["account_type"]),
    )


@measure_time
def total_balance(accounts: Iterable[Account]) -> float:
    return sum_balances(*(account.balance for account in accounts))


@measure_time
def average_balance(accounts: Iterable[Account]) -> float:
    balances = [account.balance for account in accounts]
    return mean(balances) if balances else 0.0


@log_calls("analytics", show_result=True)
def largest_balance_account(accounts: Iterable[Account]) -> Account | None:
    return max(accounts, key=lambda account: account.balance, default=None)


def make_minimum_balance_filter(minimum: float) -> BalanceFilter:
    """Closure remembers minimum."""
    def predicate(account: Account) -> bool:
        return account.balance >= minimum

    return predicate


def accounts_above(accounts: Iterable[Account], minimum: float) -> list[Account]:
    predicate = make_minimum_balance_filter(minimum)
    return filter_accounts(accounts, predicate)


def type_averages(accounts: Iterable[Account]) -> dict[str, float]:
    """Dict comprehension with aggregation."""
    return {
        account_type: mean(account.balance for account in members)
        for account_type, members in group_by_type(accounts).items()
    }


def summary(accounts: list[Account]) -> dict[str, object]:
    largest = largest_balance_account(accounts)
    return {
        "accounts": len(accounts),
        "types": len(unique_account_types(accounts)),
        "total": total_balance(accounts),
        "average": average_balance(accounts),
        "largest": largest,
    }


def pipeline(accounts: list[Account], *steps: AccountPredicate) -> list[Account]:
    """Apply a sequence of account predicates with *args."""
    result = accounts
    for step in steps:
        result = [account for account in result if step(account)]
    return result
