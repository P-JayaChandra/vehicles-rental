import unittest

from core.fleet import FleetState, VehicleRecord


class FleetTests(unittest.TestCase):
    def test_lifecycle_and_odometer(self):
        rec = VehicleRecord(1, "ka01ab1234", "Hyundai", "Creta", 2024, odometer=1000)
        self.assertEqual(rec.registration, "KA01AB1234")
        self.assertTrue(rec.can_be_booked())
        rec.transition(FleetState.RESERVED, "ops", "Customer booking")
        rec.transition(FleetState.RENTED, "ops", "Handed over")
        rec.update_odometer(1450, "ops")
        self.assertEqual(rec.odometer, 1450)
        self.assertFalse(rec.can_be_booked())
        rec.transition(FleetState.AVAILABLE, "ops", "Returned clean")
        self.assertTrue(rec.can_be_booked())

    def test_invalid_odometer_jump_raises(self):
        rec = VehicleRecord(2, "MH12CD5678", "Kia", "Seltos", 2023, odometer=5000)
        with self.assertRaises(ValueError):
            rec.update_odometer(4900, "ops")
        with self.assertRaises(ValueError):
            rec.update_odometer(12000, "ops")


if __name__ == "__main__":
    unittest.main()
