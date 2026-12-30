"""Unit tests for loans.py.

Run from this folder:  python -m unittest -v      (Windows: py -3 -m unittest -v)
"""
import unittest
from datetime import date

import loans


class DueDateTests(unittest.TestCase):
    def test_due_date_is_fourteen_days_after_borrowing(self):
        self.assertEqual(loans.due_date(date(2026, 3, 2)), date(2026, 3, 16))


class ShelfCodeTests(unittest.TestCase):
    def test_leading_the_is_ignored(self):
        self.assertEqual(loans.shelf_code("The Sample River"), "SAM")


class CanBorrowTests(unittest.TestCase):
    def test_can_borrow_below_limit(self):
        self.assertTrue(loans.can_borrow(2))

    def test_cannot_borrow_at_limit(self):
        self.assertFalse(loans.can_borrow(3))

    def test_negative_loans_raises_error(self):
        with self.assertRaises(ValueError):
            loans.can_borrow(-1)


class DaysLateTests(unittest.TestCase):
    def test_days_late_when_overdue(self):
        self.assertEqual(loans.days_late(date(2026, 3, 10), date(2026, 3, 14)), 4)

    def test_days_late_when_on_time(self):
        self.assertEqual(loans.days_late(date(2026, 3, 10), date(2026, 3, 10)), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
