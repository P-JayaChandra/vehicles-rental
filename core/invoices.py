"""Invoice creation, tax breakdown, and payment reconciliation."""
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from enum import Enum

class InvoiceStatus(str, Enum): DRAFT="draft"; ISSUED="issued"; PART_PAID="part_paid"; PAID="paid"; VOID="void"

def money(value): return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

@dataclass
class InvoiceLine:
    description: str
    quantity: Decimal
    unit_price: Decimal
    taxable: bool=True
    def total(self):
        if self.quantity < 0 or self.unit_price < 0: raise ValueError("Negative invoice line")
        return money(self.quantity*self.unit_price)

@dataclass
class Invoice:
    invoice_number: str
    customer_id: int
    booking_id: int
    issued_on: date
    tax_rate: Decimal=Decimal("0.18")
    lines: list=field(default_factory=list)
    payments: list=field(default_factory=list)
    status: InvoiceStatus=InvoiceStatus.DRAFT

    def subtotal(self): return money(sum((x.total() for x in self.lines), Decimal("0")))
    def taxable_total(self): return money(sum((x.total() for x in self.lines if x.taxable), Decimal("0")))
    def tax(self): return money(self.taxable_total()*self.tax_rate)
    def total(self): return self.subtotal()+self.tax()
    def paid(self): return money(sum((money(p["amount"]) for p in self.payments), Decimal("0")))
    def balance(self): return max(Decimal("0"), self.total()-self.paid())

    def add_line(self, description, quantity, unit_price, taxable=True):
        if self.status != InvoiceStatus.DRAFT: raise ValueError("Issued invoice is immutable")
        if not description.strip(): raise ValueError("Line description is required")
        line=InvoiceLine(description,Decimal(str(quantity)),money(unit_price),taxable); line.total(); self.lines.append(line); return line

    def issue(self):
        if self.status != InvoiceStatus.DRAFT or not self.lines: raise ValueError("Invoice cannot be issued")
        self.status=InvoiceStatus.ISSUED; return self

    def record_payment(self, amount, reference, paid_on=None):
        amount=money(amount)
        if self.status in (InvoiceStatus.DRAFT,InvoiceStatus.VOID): raise ValueError("Invoice is not payable")
        if amount <= 0 or amount > self.balance(): raise ValueError("Invalid payment amount")
        if not reference.strip(): raise ValueError("Payment reference is required")
        self.payments.append({"amount":str(amount),"reference":reference,"date":str(paid_on or date.today())})
        self.status=InvoiceStatus.PAID if self.balance()==0 else InvoiceStatus.PART_PAID
        return self.balance()

    def void(self, reason):
        if self.paid() > 0: raise ValueError("Refund payments before voiding")
        if not reason.strip(): raise ValueError("Void reason is required")
        self.status=InvoiceStatus.VOID; return self
