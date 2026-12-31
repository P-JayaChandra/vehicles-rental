import unittest

from enterprise.vehicle_rules import (
    VehicleCategory,
    VehicleSpec,
    VehicleStatus,
    fuel_efficiency,
    service_due,
    transition,
    vehicle_age,
)


class EnterpriseVehicleTests(unittest.TestCase):
    def test_vehicle_spec_and_transitions(self):
        spec = VehicleSpec("KA01AB1234", VehicleCategory.SUV, 5, "Petrol", "Automatic", 2200, 12000).validate()
        self.assertEqual(spec.seats, 5)
        self.assertEqual(transition(VehicleStatus.AVAILABLE, VehicleStatus.RESERVED), VehicleStatus.RESERVED)
        with self.assertRaises(ValueError):
            transition(VehicleStatus.RETIRED, VehicleStatus.AVAILABLE)

    def test_efficiency_service_and_age(self):
        self.assertEqual(fuel_efficiency(300, 20), 15.0)
        self.assertEqual(service_due(15000, 9000, 5000), {"due": True, "remaining_km": 0})
        self.assertEqual(vehicle_age(2022, 2027), 5)


if __name__ == "__main__":
    unittest.main()
