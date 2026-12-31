import unittest

from enterprise.fleet_capacity import CapacitySnapshot, recommended_fleet_size, shortage


class EnterpriseFleetCapacityTests(unittest.TestCase):
    def test_snapshot_metrics_and_sizing(self):
        snap = CapacitySnapshot(total=20, available=5, reserved=4, rented=8, maintenance=2).validate()
        self.assertEqual(snap.idle, 1)
        self.assertEqual(snap.active, 12)
        self.assertEqual(snap.availability_percent, 25.0)
        self.assertEqual(snap.maintenance_percent, 10.0)
        self.assertEqual(recommended_fleet_size(15, 0.75), 20)
        self.assertEqual(shortage(snap, 8), 3)


if __name__ == "__main__":
    unittest.main()
