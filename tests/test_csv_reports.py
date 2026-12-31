import unittest
from datetime import date
from decimal import Decimal
from types import SimpleNamespace

from core.csv_reports import bookings_csv, vehicles_csv


class CsvReportsTests(unittest.TestCase):
    def test_bookings_csv_header_and_row(self):
        booking = SimpleNamespace(
            booking_code="VR270101AB",
            customer=SimpleNamespace(name="Riya", email="riya@example.com"),
            vehicle=SimpleNamespace(name="Kia Seltos"),
            start_date=date(2027, 1, 1),
            end_date=date(2027, 1, 3),
            days=2,
            total_amount=Decimal("6800.00"),
            status="Confirmed",
            payment_status="Paid",
        )
        out = bookings_csv([booking])
        self.assertIn("Booking code,Customer,Email", out)
        self.assertIn("VR270101AB,Riya,riya@example.com,Kia Seltos", out)

    def test_vehicles_csv_header_and_row(self):
        vehicle = SimpleNamespace(
            id=1, name="Creta", brand="Hyundai", category="Car",
            fuel="Petrol", transmission="Automatic", seats=5,
            daily_rate=Decimal("2200.00"), active=True,
        )
        out = vehicles_csv([vehicle])
        self.assertIn("ID,Name,Brand,Category", out)
        self.assertIn("1,Creta,Hyundai,Car,Petrol,Automatic,5,2200.00,True", out)


if __name__ == "__main__":
    unittest.main()
