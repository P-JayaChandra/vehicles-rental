import unittest
from decimal import Decimal

from enterprise.money import Money, add_tax, allocate, apply_discount


class EnterpriseMoneyTests(unittest.TestCase):
    def test_tax_discount_and_allocation(self):
        self.assertEqual(add_tax(1000, 18)["total"], Decimal("1180.00"))
        self.assertEqual(apply_discount(1000, 10)["payable"], Decimal("900.00"))
        parts = allocate(100, [1, 1, 1])
        self.assertEqual(sum(parts), Decimal("100.00"))
        self.assertEqual(len(parts), 3)

    def test_money_arithmetic(self):
        a = Money(100.5, "INR")
        b = Money(49.5, "INR")
        self.assertEqual((a + b).format(), "INR 150.00")
        self.assertEqual((a - b).value, Decimal("51.00"))
        with self.assertRaises(TypeError):
            _ = a + Money(10, "USD")


if __name__ == "__main__":
    unittest.main()
