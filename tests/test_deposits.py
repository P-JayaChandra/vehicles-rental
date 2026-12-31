import unittest
from decimal import Decimal

from core.deposits import Deposit, DepositState


class DepositTests(unittest.TestCase):
    def test_deduct_and_refund_remainder(self):
        d = Deposit(booking_id=1, held_amount=Decimal("2000"))
        self.assertEqual(d.deduct(Decimal("350"), "Fuel"), Decimal("1650.00"))
        self.assertEqual(d.state, DepositState.PARTIAL)
        self.assertEqual(d.refund(), Decimal("1650.00"))
        self.assertEqual(d.state, DepositState.REFUNDED)
        self.assertEqual(d.available(), Decimal("0.00"))

    def test_forfeit_deposit(self):
        d = Deposit(booking_id=2, held_amount=Decimal("500"))
        total = d.forfeit("Severe damage")
        self.assertEqual(total, Decimal("500.00"))
        self.assertEqual(d.state, DepositState.FORFEITED)

    def test_invalid_deposit_rejected(self):
        with self.assertRaises(ValueError):
            Deposit(booking_id=3, held_amount=Decimal("0"))


if __name__ == "__main__":
    unittest.main()
