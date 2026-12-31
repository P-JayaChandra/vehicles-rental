import unittest
from decimal import Decimal

from enterprise.payment_rules import (
    PaymentState,
    ledger_balance,
    payment_transition,
    reconcile,
    refund_amount,
    split_payment,
)


class EnterprisePaymentTests(unittest.TestCase):
    def test_transitions_and_reconciliation(self):
        self.assertEqual(payment_transition(PaymentState.INITIATED, PaymentState.AUTHORIZED), PaymentState.AUTHORIZED)
        self.assertEqual(payment_transition(PaymentState.AUTHORIZED, PaymentState.CAPTURED), PaymentState.CAPTURED)
        self.assertTrue(reconcile(1000, 1000)["matched"])
        self.assertEqual(reconcile(1000, 990)["direction"], "under")

    def test_refund_ledger_and_split(self):
        self.assertEqual(refund_amount(1000, 400, 200), Decimal("400"))
        bal = ledger_balance([{"debit": 500}, {"credit": 200}])
        self.assertEqual(bal, Decimal("300"))
        parts = split_payment(100, [1, 1, 1])
        self.assertEqual(sum(parts), Decimal("100"))


if __name__ == "__main__":
    unittest.main()
