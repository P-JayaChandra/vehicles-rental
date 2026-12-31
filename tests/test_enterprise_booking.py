import unittest
from datetime import date

from enterprise.booking_rules import (
    BookingStatus,
    booking_reference,
    calculate_late_fee,
    cancellation_refund,
    eligible_driver,
    extension_total,
    transition,
    validate_period,
)


class EnterpriseBookingTests(unittest.TestCase):
    def test_lifecycle_and_validation(self):
        self.assertEqual(transition(BookingStatus.PENDING, BookingStatus.CONFIRMED), BookingStatus.CONFIRMED)
        with self.assertRaises(ValueError):
            transition(BookingStatus.CANCELLED, BookingStatus.ACTIVE)
        self.assertEqual(validate_period(date(2027, 1, 1), date(2027, 1, 3), date(2027, 1, 1)), 3)

    def test_fees_and_reference(self):
        self.assertEqual(cancellation_refund(2000, 7), 2000.0)
        self.assertEqual(cancellation_refund(2000, 3), 1500.0)
        self.assertEqual(extension_total(1000, 2, service_fee=100), 2100.0)
        self.assertEqual(calculate_late_fee(1000, 2), 3000.0)
        self.assertTrue(eligible_driver(25, 3))
        self.assertEqual(booking_reference(42, 2027), "VLR-2027-0000042")


if __name__ == "__main__":
    unittest.main()
