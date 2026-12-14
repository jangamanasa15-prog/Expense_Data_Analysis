"""Normal and boundary tests for the expense cleaning functions."""
import unittest
import pandas as pd
from clean import clean_expenses, category_totals

class ExpenseCleaningTests(unittest.TestCase):
    def test_normal_case_removes_duplicate_and_fills_missing(self):
        sample = pd.DataFrame({
            "Date": ["2026-01-01", "2026-01-02", "2026-01-02"],
            "Category": ["Food", "Food", "Food"],
            "Amount": [100, None, None],
        })
        result = clean_expenses(sample)
        self.assertEqual(len(result), 2)  # duplicate row removed
        self.assertFalse(result["Amount"].isna().any())
        self.assertTrue((result["Amount"] >= 0).all())

    def test_category_totals(self):
        sample = pd.DataFrame({
            "Date": ["2026-01-01", "2026-01-02"],
            "Category": ["Food", "Travel"],
            "Amount": [100, 200],
        })
        totals = category_totals(sample)
        self.assertEqual(totals["Food"], 100)
        self.assertEqual(totals["Travel"], 200)

    def test_empty_dataset_boundary(self):
        empty = pd.DataFrame(columns=["Date", "Category", "Amount"])
        result = clean_expenses(empty)
        self.assertTrue(result.empty)
        self.assertTrue(category_totals(result).empty)

    def test_all_amounts_missing_boundary(self):
        sample = pd.DataFrame({
            "Date": ["2026-01-01", "2026-01-02"],
            "Category": ["Food", "Food"],
            "Amount": [None, None],
        })
        result = clean_expenses(sample)
        self.assertEqual(result["Amount"].tolist(), [0.0, 0.0])

    def test_missing_required_column(self):
        sample = pd.DataFrame({"Date": ["2026-01-01"], "Amount": [100]})
        with self.assertRaises(ValueError):
            clean_expenses(sample)

if __name__ == "__main__":
    unittest.main()
