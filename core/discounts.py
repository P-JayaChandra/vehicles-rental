"""Coupon validation and discount application."""
from dataclasses import dataclass
from datetime import date
from decimal import Decimal

@dataclass(frozen=True)
class Coupon:
    code: str
    percent: Decimal
    expires_on: date
    minimum_spend: Decimal=Decimal("0")
    active: bool=True

def apply_coupon(coupon,subtotal,today=None):
    today=today or date.today(); subtotal=Decimal(str(subtotal))
    if not coupon.active: raise ValueError("Coupon is inactive")
    if today > coupon.expires_on: raise ValueError("Coupon has expired")
    if subtotal < coupon.minimum_spend: raise ValueError("Minimum spend not reached")
    if not 0 < coupon.percent <= 100: raise ValueError("Invalid coupon percentage")
    return (subtotal*coupon.percent/Decimal("100")).quantize(Decimal("0.01"))
