import unittest

from core.contracts import Contract, ContractStatus


class ContractTests(unittest.TestCase):
    def test_sign_amend_and_close_flow(self):
        c = Contract("CTR-1", 10, 2, "v1", "Standard rental terms")
        sig = "a" * 20
        self.assertEqual(c.sign("customer", "Alex", True, sig), ContractStatus.CUSTOMER_SIGNED)
        self.assertEqual(c.sign("operator", "Velora", True, sig), ContractStatus.ACTIVE)

        c.amend("v2", "Updated mileage cap", "Manager")
        self.assertEqual(c.status, ContractStatus.PREPARED)
        self.assertEqual(len(c.amendments), 1)

        c.sign("customer", "Alex", True, sig)
        c.sign("operator", "Velora", True, sig)
        receipt = c.close("Velora", "No damage observed")
        self.assertEqual(c.status, ContractStatus.CLOSED)
        self.assertEqual(receipt["closed_by"], "Velora")

    def test_sign_rejects_short_hash(self):
        c = Contract("CTR-2", 11, 3, "v1", "Terms")
        with self.assertRaises(ValueError):
            c.sign("customer", "Alex", True, "short")


if __name__ == "__main__":
    unittest.main()
