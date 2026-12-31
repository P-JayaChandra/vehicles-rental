"""Money parsing, rounding and allocation helpers."""
from decimal import Decimal, ROUND_HALF_UP
from dataclasses import dataclass

CENT=Decimal("0.01")
def amount(value):
    result=Decimal(str(value))
    if not result.is_finite(): raise ValueError("amount must be finite")
    return result.quantize(CENT,rounding=ROUND_HALF_UP)
def non_negative(value):
    result=amount(value)
    if result < 0: raise ValueError("amount cannot be negative")
    return result
def percentage(base, rate): return amount(non_negative(base)*Decimal(str(rate))/Decimal("100"))
def add_tax(base, rate):
    base=non_negative(base); tax=percentage(base,rate)
    return {"base":base,"tax":tax,"total":amount(base+tax)}
def allocate(total, weights):
    total=non_negative(total); weights=[Decimal(str(w)) for w in weights]
    if not weights or any(w<0 for w in weights) or sum(weights)==0: raise ValueError("invalid weights")
    denominator=sum(weights); result=[]; used=Decimal("0.00")
    for weight in weights[:-1]:
        part=amount(total*weight/denominator); result.append(part); used+=part
    result.append(amount(total-used)); return result
def apply_discount(price, rate):
    price=non_negative(price)
    if not 0 <= Decimal(str(rate)) <= 100: raise ValueError("discount must be 0..100")
    discount=percentage(price,rate)
    return {"original":price,"discount":discount,"payable":amount(price-discount)}
@dataclass(frozen=True)
class Money:
    value: Decimal
    currency: str="INR"
    def __post_init__(self):
        if len(self.currency)!=3: raise ValueError("currency must be a three-letter code")
        object.__setattr__(self,"value",amount(self.value))
    def __add__(self,other):
        if not isinstance(other,Money) or self.currency!=other.currency: raise TypeError("currency mismatch")
        return Money(self.value+other.value,self.currency)
    def __sub__(self,other):
        if not isinstance(other,Money) or self.currency!=other.currency: raise TypeError("currency mismatch")
        return Money(self.value-other.value,self.currency)
    def format(self): return f"{self.currency} {self.value:,.2f}"
