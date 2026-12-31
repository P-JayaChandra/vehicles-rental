import unittest

from core.locations import GeoPoint, RentalLocation, validate_route_stops


class LocationsTests(unittest.TestCase):
    def test_geopoint_and_location_support(self):
        p1 = GeoPoint(12.9716, 77.5946)
        p2 = GeoPoint(12.9352, 77.6245)
        loc = RentalLocation(1, "Central", "MG Road", p1, service_radius_km=15)
        self.assertTrue(loc.supports(p2))
        loc.add_vehicle(10)
        self.assertIn(10, loc.vehicle_ids)
        loc.remove_vehicle(10)
        self.assertNotIn(10, loc.vehicle_ids)
        self.assertEqual(loc.nearby([loc], p2), [loc])

    def test_route_validation(self):
        a = GeoPoint(12.9716, 77.5946)
        b = GeoPoint(13.0827, 80.2707)
        dist = validate_route_stops([a, b], max_distance_km=500)
        self.assertGreater(dist, 250)
        with self.assertRaises(ValueError):
            validate_route_stops([a])


if __name__ == "__main__":
    unittest.main()
