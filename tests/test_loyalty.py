import unittest
from decimal import Decimal

from core.loyalty import LoyaltyAccount, Tier


class LoyaltyTests(unittest.TestCase):
    def test_earn_tier_and_redeem(self):
        acc = LoyaltyAccount(customer_id=1)
        self.assertEqual(acc.tier(), Tier.BRONZE)
        earned = acc.earn(Decimal("25000"), booking_id=101)
        self.assertEqual(earned, 250)
        value = acc.redeem(200, "REWARD200")
        self.assertEqual(value, Decimal("2"))
        self.assertEqual(acc.points, 50)
        acc.adjust(50, "Goodwill bonus", "admin")
        self.assertEqual(len(acc.statement()), 3)

    def test_redeem_requires_multiples_of_100(self):
        acc = LoyaltyAccount(customer_id=2, points=500, lifetime_points=500)
        with self.assertRaises(ValueError):
            acc.redeem(150, "BAD")


if __name__ == "__main__":
    unittest.main()
