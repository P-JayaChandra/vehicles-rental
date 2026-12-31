import io
import unittest
from decimal import Decimal

from core.import_export import read_vehicle_rows


class ImportExportTests(unittest.TestCase):
    def test_read_valid_vehicle_rows(self):
        data = io.StringIO("name,brand,category,daily_rate\nCreta,Hyundai,Car,2200\nDuke,KTM,Bike,1100\n")
        rows = list(read_vehicle_rows(data))
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["daily_rate"], Decimal("2200"))

    def test_missing_columns_raises(self):
        data = io.StringIO("name,brand\nCreta,Hyundai\n")
        with self.assertRaises(ValueError):
            list(read_vehicle_rows(data))

    def test_invalid_category_raises(self):
        data = io.StringIO("name,brand,category,daily_rate\nTruck,Tata,Truck,3000\n")
        with self.assertRaises(ValueError):
            list(read_vehicle_rows(data))


if __name__ == "__main__":
    unittest.main()
