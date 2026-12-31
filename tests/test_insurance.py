import unittest
from datetime import date
from decimal import Decimal

from core.insurance import InsurancePolicy, PolicyState, coverage_for_rental


class InsuranceTests(unittest.TestCase):
    def test_activate_coverage_and_claim(self):
        pol = InsurancePolicy(
            policy_id="POL-1",
            vehicle_id=1,
            provider="SafeDrive",
            coverage_limit=Decimal("50000"),
            deductible=Decimal("2000"),
            starts_on=date(2027, 1, 1),
            ends_on=date(2027, 12, 31),
        )
        pol.activate(today=date(2027, 2, 1))
        self.assertEqual(pol.state, PolicyState.ACTIVE)
        self.assertTrue(coverage_for_rental(pol, date(2027, 3, 1), date(2027, 3, 5)))
        self.assertFalse(coverage_for_rental(pol, date(2026, 12, 30), date(2027, 1, 2)))

        payout = pol.record_claim(Decimal("12000"))
        self.assertEqual(payout["approved"], Decimal("10000"))
        self.assertEqual(payout["customer_excess"], Decimal("2000"))
        self.assertEqual(pol.state, PolicyState.CLAIMED)

    def test_suspend_and_expire(self):
        pol = InsurancePolicy(
            "POL-2", 2, "SafeDrive", Decimal("10000"), Decimal("500"),
            date(2026, 1, 1), date(2026, 6, 30),
        )
        pol.activate(today=date(2026, 2, 1))
        pol.suspend()
        self.assertEqual(pol.state, PolicyState.SUSPENDED)
        pol.expire(today=date(2026, 7, 1))
        self.assertEqual(pol.state, PolicyState.EXPIRED)


if __name__ == "__main__":
    unittest.main()
