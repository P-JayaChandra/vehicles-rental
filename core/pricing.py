"""Deterministic rental pricing and invoice calculations."""
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from datetime import date

@dataclass(frozen=True)
class PriceBreakdown:
    days: int
    daily_rate: Decimal
    base_amount: Decimal
    discount: Decimal
    tax: Decimal
    deposit: Decimal
    total: Decimal

def money(value):
    return Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def calculate_price(daily_rate, start: date, end: date, category="Car", discount_percent=0, tax_percent=0):
    if end <= start: raise ValueError("Return date must be after pickup date")
    if daily_rate <= 0: raise ValueError("Daily rate must be positive")
    if not 0 <= discount_percent <= 100 or not 0 <= tax_percent <= 100: raise ValueError("Invalid percentage")
    days=(end-start).days; rate=money(daily_rate); base=money(rate*days)
    discount=money(base*Decimal(str(discount_percent))/100)
    taxable=base-discount; tax=money(taxable*Decimal(str(tax_percent))/100)
    deposit=Decimal("2000.00") if category.lower()=="car" else Decimal("500.00")
    return PriceBreakdown(days,rate,base,discount,tax,deposit,money(taxable+tax+deposit))
