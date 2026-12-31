import unittest
from datetime import date, timedelta

from core.driver import DriverProfile, Verification


class DriverTests(unittest.TestCase):
    def test_verify_and_eligibility(self):
        profile = DriverProfile(
            customer_id=1,
            full_name="Aarav Mehta",
            date_of_birth=date(1998, 5, 10),
            licence_number="DL012020001",
            licence_expiry=date(2030, 5, 10),
            categories={"Car"},
        )
        self.assertFalse(profile.eligible("Car", day=date(2027, 1, 1)))
        profile.verify("admin", True, "Checked ID")
        self.assertEqual(profile.verification, Verification.VERIFIED)
        self.assertTrue(profile.eligible("Car", day=date(2027, 1, 1)))
        self.assertFalse(profile.eligible("Bike", day=date(2027, 1, 1)))

    def test_violations_and_renewal(self):
        profile = DriverProfile(
            customer_id=2,
            full_name="Neha Rao",
            date_of_birth=date(1995, 3, 20),
            licence_number="KA012020002",
            licence_expiry=date.today() + timedelta(days=30),
            categories={"Car"},
        )
        profile.verify("admin", True)
        profile.add_violation(5, "Speeding")
        self.assertFalse(profile.eligible("Car"))
        profile.renew_licence("KA012026999", date.today() + timedelta(days=365))
        self.assertEqual(profile.verification, Verification.PENDING)


if __name__ == "__main__":
    unittest.main()
