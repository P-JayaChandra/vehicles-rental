import unittest
from datetime import date
from decimal import Decimal

from core.expenses import Expense, ExpenseBook, ExpenseCategory


class ExpensesTests(unittest.TestCase):
    def test_expense_book_totals_and_removal(self):
        book = ExpenseBook()
        book.add(Expense("E1", 1, ExpenseCategory.FUEL, Decimal("1200"), date(2027, 1, 5), "IOCL"))
        book.add(Expense("E2", 1, ExpenseCategory.REPAIR, Decimal("800"), date(2027, 1, 12), "AutoFix"))
        book.add(Expense("E3", 2, ExpenseCategory.FUEL, Decimal("500"), date(2027, 2, 1), "BPCL"))
        self.assertEqual(book.total(), Decimal("2500"))
        self.assertEqual(book.total(category=ExpenseCategory.FUEL), Decimal("1700"))
        self.assertEqual(book.vehicle_cost(1), Decimal("2000"))
        self.assertEqual(book.by_category()[ExpenseCategory.REPAIR], Decimal("800"))
        removed = book.remove("E3", "Entered in error")
        self.assertEqual(removed.expense_id, "E3")
        self.assertEqual(book.total(), Decimal("2000"))

    def test_duplicate_expense_rejected(self):
        book = ExpenseBook()
        exp = Expense("E1", 1, ExpenseCategory.TOLL, Decimal("100"), date(2027, 1, 1), "NHAI")
        book.add(exp)
        with self.assertRaises(ValueError):
            book.add(exp)


if __name__ == "__main__":
    unittest.main()
