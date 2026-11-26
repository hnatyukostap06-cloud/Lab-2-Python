"""Entry point for demonstration."""

from __future__ import annotations

from .analytics import (
    accounts_above,
    average_balance,
    largest_balance_account,
    make_account,
    make_minimum_balance_filter,
    pipeline,
    sum_balances,
    summary,
    total_balance,
    type_averages,
)
from .benchmark import format_table, run
from .data import ACCOUNT_TYPES, load_accounts
from .processors import (
    account_index,
    accounts_per_type,
    count_accounts_by_type,
    find_account,
    group_by_type,
    sort_accounts,
    unique_account_types,
)


def main() -> None:
    accounts = load_accounts()

    print("╔══════════════════════════════════════════════════════════════╗")
    print("║  АНАЛІЗ СИСТЕМИ БАНКІВСЬКИХ РАХУНКІВ                       ║")
    print("║  Лабораторна робота №2 — Варіант №3                        ║")
    print("╚══════════════════════════════════════════════════════════════╝")

    print("\n┌─ 1. ВИХІДНІ ДАНІ ───────────────────────────────────────────┐")
    print(f"│ Типи рахунків (tuple): {', '.join(ACCOUNT_TYPES)}")
    print(f"│ Кількість записів (list): {len(accounts)}")
    print(f"│ Унікальні типи (set): {', '.join(sorted(unique_account_types(accounts)))}")
    print("└──────────────────────────────────────────────────────────────┘")

    print("\n┌─ 2. ПОШУК ЗА НОМЕРОМ ТА DICT-INDEX ────────────────────────┐")
    found = find_account(accounts, "UA-1005")
    print(f"│ Лінійний пошук: UA-1005 -> {found.name if found else 'не знайдено'}")
    index = account_index(accounts)
    indexed = index["UA-1005"]
    print(f"│ Пошук у dict:    UA-1005 -> {indexed.name}")
    print("└──────────────────────────────────────────────────────────────┘")

    print("\n┌─ 3. ГРУПУВАННЯ ТА АГРЕГАЦІЯ ───────────────────────────────┐")
    print("│ Тип рахунку     │ Кількість │ Середній баланс, грн │")
    print("│─────────────────┼───────────┼─────────────────────│")
    for account_type, members in group_by_type(accounts).items():
        average = sum(a.balance for a in members) / len(members)
        print(f"│ {account_type:<15} │ {len(members):^9} │ {average:>19,.2f} │")
    print("│─────────────────┴───────────┴─────────────────────│")
    print(f"│ Загальна сума:     {total_balance(accounts):>22,.2f} грн │")
    print(f"│ Середній баланс:   {average_balance(accounts):>22,.2f} грн │")
    largest = largest_balance_account(accounts)
    print(f"│ Максимальний:      {largest.balance:>22,.2f} грн │")
    print(f"│ Клієнт:            {largest.name:<22} {largest.account_number} │")
    print("└──────────────────────────────────────────────────────────────┘")

    print("\n┌─ 4. ФІЛЬТРАЦІЯ І СОРТУВАННЯ ──────────────────────────────┐")
    filtered = accounts_above(accounts, 50000)
    print("│ Рахунки з балансом ≥ 50 000 грн:")
    for account in filtered:
        print(f"│   • {account.account_number:<8} {account.name:<20} {account.balance:>10,.2f} грн")
    print("│")
    print("│ Порядок рахунків за спаданням балансу:")
    descending = sort_accounts(accounts, reverse=True)
    print("│   " + " -> ".join(account.account_number for account in descending))
    print("└──────────────────────────────────────────────────────────────┘")

    print("\n┌─ 5. *ARGS, **KWARGS ТА CLOSURE ────────────────────────────┐")
    print(f"│ sum_balances(100, 250.5, 49.5) = {sum_balances(100.0, 250.5, 49.5):,.2f}")
    created = make_account(
        name="Тест Тестовий",
        account_number="UA-9999",
        balance=1000,
        account_type="Поточний",
    )
    print(f"│ make_account(**kwargs) -> {created.account_number}, баланс {created.balance:,.2f} грн")
    at_least_30k = make_minimum_balance_filter(30000)
    closure_numbers = [a.account_number for a in accounts if at_least_30k(a)]
    print("│ Рахунки, що запам’ятали поріг 30 000: " + ", ".join(closure_numbers))
    pipelined = pipeline(
        accounts,
        lambda account: account.balance >= 0,
        lambda account: account.account_type in {"Поточний", "Депозитний"},
    )
    print("│ Pipeline: " + ", ".join(account.account_number for account in pipelined))
    print("└──────────────────────────────────────────────────────────────┘")

    print("\n┌─ 6. BENCHMARK: ПОШУК У LIST І DICT ────────────────────────┐")
    print(format_table(run()).replace("\n", "\n│ "))
    print("└──────────────────────────────────────────────────────────────┘")


if __name__ == "__main__":
    main()
