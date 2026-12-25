import unittest
from datetime import date

from src.household.main import CATEGORIES


class HouseholdProjectTests(unittest.TestCase):
    def test_income_categories_exist(self):
        self.assertIn("Доход", CATEGORIES)
        self.assertIn("Зарплата", CATEGORIES["Доход"])

    def test_expense_categories_exist(self):
        self.assertIn("Расход", CATEGORIES)
        self.assertIn("Продукты", CATEGORIES["Расход"])

    def test_categories_are_not_empty(self):
        self.assertTrue(all(items for items in CATEGORIES.values()))

    def test_iso_date_is_valid(self):
        self.assertEqual(date.fromisoformat("2026-12-25").isoformat(), "2026-12-25")


if __name__ == "__main__":
    unittest.main()
