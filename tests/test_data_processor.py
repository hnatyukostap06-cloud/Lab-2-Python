import unittest

from data_processor.analytics import (
    accounts_above,
    average_balance,
    make_account,
    make_minimum_balance_filter,
    sum_balances,
    total_balance,
)
from data_processor.data import load_accounts
from data_processor.processors import (
    account_index,
    accounts_per_type,
    count_accounts_by_type,
    find_account,
    group_by_type,
    sort_accounts,
    unique_account_types,
)


class DataProcessorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.accounts = load_accounts()

    def test_loads_list_with_expected_size(self) -> None:
        self.assertEqual(len(self.accounts), 8)

    def test_account_types_set(self) -> None:
        self.assertEqual(
            unique_account_types(self.accounts),
            {"Поточний", "Депозитний", "Кредитний"},
        )

    def test_find_account_linear(self) -> None:
        account = find_account(self.accounts, "UA-1005")
        self.assertIsNotNone(account)
        self.assertEqual(account.name, "Наталія Кравчук")

    def test_account_index(self) -> None:
        index = account_index(self.accounts)
        self.assertEqual(index["UA-1001"].name, "Олена Петренко")

    def test_grouping_and_counter(self) -> None:
        grouped = group_by_type(self.accounts)
        self.assertEqual(len(grouped["Поточний"]), 3)
        self.assertEqual(count_accounts_by_type(self.accounts)["Депозитний"], 2)
        self.assertEqual(accounts_per_type(self.accounts)["Кредитний"], 3)

    def test_balance_totals_and_average(self) -> None:
        self.assertEqual(sum_balances(100.0, 250.5, 49.5), 400.0)
        self.assertEqual(total_balance(self.accounts), 304101.9)
        self.assertAlmostEqual(average_balance(self.accounts), 38012.7375)

    def test_filter_closure_and_sort(self) -> None:
        at_least_50k = make_minimum_balance_filter(50000)
        filtered = accounts_above(self.accounts, 50000)
        self.assertTrue(all(at_least_50k(account) for account in filtered))
        descending = sort_accounts(self.accounts, reverse=True)
        balances = [account.balance for account in descending]
        self.assertEqual(balances, sorted(balances, reverse=True))

    def test_make_account_kwargs(self) -> None:
        account = make_account(
            name="Тест",
            account_number="UA-9999",
            balance="1000",
            account_type="Поточний",
        )
        self.assertEqual(account.account_number, "UA-9999")


if __name__ == "__main__":
    unittest.main()
