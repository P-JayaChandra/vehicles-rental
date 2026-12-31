import unittest
from datetime import datetime
from decimal import Decimal
from types import SimpleNamespace

from core.analytics import (
    booking_status_counts,
    dashboard_summary,
    revenue_by_month,
    vehicle_popularity,
)


class AnalyticsTests(unittest.TestCase):
    def setUp(self):
        self.bookings = [
            SimpleNamespace(
                status="Confirmed",
                payment_status="Paid",
                rental_total=Decimal("2000.00"),
                created_at=datetime(2027, 1, 10),
                vehicle=SimpleNamespace(name="Creta"),
            ),
            SimpleNamespace(
                status="Pending",
                payment_status="Unpaid",
                rental_total=Decimal("900.00"),
                created_at=datetime(2027, 1, 15),
                vehicle=SimpleNamespace(name="Creta"),
            ),
            SimpleNamespace(
                status="Confirmed",
                payment_status="Paid",
                rental_total=Decimal("1500.00"),
                created_at=datetime(2027, 2, 5),
                vehicle=SimpleNamespace(name="Swift"),
            ),
        ]

    def test_booking_status_counts(self):
        self.assertEqual(
            booking_status_counts(self.bookings),
            {"Confirmed": 2, "Pending": 1},
        )

    def test_revenue_by_month(self):
        self.assertEqual(
            revenue_by_month(self.bookings),
            {"2027-01": Decimal("2000.00"), "2027-02": Decimal("1500.00")},
        )

    def test_vehicle_popularity(self):
        self.assertEqual(
            vehicle_popularity(self.bookings),
            [("Creta", 2), ("Swift", 1)],
        )

    def test_dashboard_summary(self):
        summary = dashboard_summary([1, 2], [1, 2, 3], self.bookings)
        self.assertEqual(summary["users"], 2)
        self.assertEqual(summary["vehicles"], 3)
        self.assertEqual(summary["bookings"], 3)
        self.assertEqual(summary["paid_revenue"], Decimal("3500.00"))


if __name__ == "__main__":
    unittest.main()
