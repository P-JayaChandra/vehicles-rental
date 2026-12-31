import unittest
from datetime import date
from decimal import Decimal

from core.invoices import Invoice, InvoiceStatus


class InvoicesTests(unittest.TestCase):
    def test_invoice_issue_and_partial_then_full_payment(self):
        inv = Invoice("INV-001", 1, 10, date(2027, 1, 1), tax_rate=Decimal("0.18"))
        inv.add_line("Car rental (2 days)", 2, 1000, taxable=True)
        inv.add_line("Refundable deposit", 1, 2000, taxable=False)
        self.assertEqual(inv.subtotal(), Decimal("4000.00"))
        self.assertEqual(inv.tax(), Decimal("360.00"))
        self.assertEqual(inv.total(), Decimal("4360.00"))

        inv.issue()
        self.assertEqual(inv.status, InvoiceStatus.ISSUED)
        inv.record_payment(2000, "TXN-1", paid_on=date(2027, 1, 1))
        self.assertEqual(inv.status, InvoiceStatus.PART_PAID)
        inv.record_payment(2360, "TXN-2", paid_on=date(2027, 1, 2))
        self.assertEqual(inv.status, InvoiceStatus.PAID)
        self.assertEqual(inv.balance(), Decimal("0"))

    def test_void_unpaid_invoice(self):
        inv = Invoice("INV-002", 2, 11, date(2027, 1, 1))
        inv.add_line("Bike rental", 1, 500)
        inv.issue()
        inv.void("Customer cancelled")
        self.assertEqual(inv.status, InvoiceStatus.VOID)


if __name__ == "__main__":
    unittest.main()
