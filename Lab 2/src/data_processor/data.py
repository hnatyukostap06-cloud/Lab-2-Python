"""Вхідні дані та модель банківського рахунку."""

from __future__ import annotations

from typing import NamedTuple


class Account(NamedTuple):
    """Immutable record used for set and dict keys."""

    name: str
    account_number: str
    balance: float
    account_type: str


ACCOUNT_TYPES: tuple[str, ...] = ("Поточний", "Депозитний", "Кредитний")

_RAW_ACCOUNTS: list[tuple[str, str, float, str]] = [
    ("Олена Петренко", "UA-1001", 24500.50, "Поточний"),
    ("Іван Коваль", "UA-1002", 82000.00, "Депозитний"),
    ("Марія Бойко", "UA-1003", 12350.75, "Поточний"),
    ("Андрій Шевчук", "UA-1004", 31500.00, "Кредитний"),
    ("Наталія Кравчук", "UA-1005", 96750.40, "Депозитний"),
    ("Олег Мельник", "UA-1006", -4200.00, "Кредитний"),
    ("Юлія Ткаченко", "UA-1007", 54000.25, "Поточний"),
    ("Дмитро Савченко", "UA-1008", 7200.00, "Кредитний"),
]


def load_accounts() -> list[Account]:
    """Return a fresh list of account records."""
    return [
        Account(name, number, balance, account_type)
        for name, number, balance, account_type in _RAW_ACCOUNTS
    ]
