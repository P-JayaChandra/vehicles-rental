import unittest
from datetime import date

from enterprise.document_rules import (
    document_number,
    retention_expiry,
    safe_extension,
    should_archive,
    validate_file_name,
)


class EnterpriseDocumentsTests(unittest.TestCase):
    def test_numbering_and_retention(self):
        self.assertEqual(document_number("INV", 2027, 7), "INV-2027-000007")
        self.assertEqual(retention_expiry(date(2024, 2, 29), 1), date(2025, 2, 28))
        self.assertTrue(should_archive(date(2026, 1, 1), date(2027, 1, 1), 365))

    def test_filename_and_extension(self):
        self.assertEqual(validate_file_name("license.pdf"), "license.pdf")
        with self.assertRaises(ValueError):
            validate_file_name("../secret.pdf")
        self.assertEqual(safe_extension("scan.JPG", {"jpg", "png"}), "jpg")


if __name__ == "__main__":
    unittest.main()
