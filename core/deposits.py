"""Security deposit holds, deductions, and refunds."""
from dataclasses import dataclass, field
from decimal import Decimal, ROUND_HALF_UP
from enum import Enum
class DepositState(str,Enum): HELD="held"; PARTIAL="partial"; REFUNDED="refunded"; FORFEITED="forfeited"
def cash(v): return Decimal(str(v)).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
@dataclass
class Deposit:
    booking_id:int
    held_amount:Decimal
    state:DepositState=DepositState.HELD
    deductions:list=field(default_factory=list)
    refunded:Decimal=Decimal("0")
    def __post_init__(self):
        self.held_amount=cash(self.held_amount)
        if self.held_amount <= 0: raise ValueError("Deposit must be positive")
    def deducted(self): return sum((cash(x["amount"]) for x in self.deductions),Decimal("0"))
    def available(self): return self.held_amount-self.deducted()-self.refunded
    def deduct(self, amount, category, evidence=None):
        amount=cash(amount)
        if self.state not in (DepositState.HELD,DepositState.PARTIAL): raise ValueError("Deposit is closed")
        if amount <= 0 or amount > self.available(): raise ValueError("Invalid deduction")
        if not category.strip(): raise ValueError("Deduction category is required")
        self.deductions.append({"amount":str(amount),"category":category,"evidence":evidence})
        self.state=DepositState.PARTIAL; return self.available()
    def refund(self, amount=None):
        if self.state in (DepositState.REFUNDED,DepositState.FORFEITED): raise ValueError("Deposit already closed")
        value=self.available() if amount is None else cash(amount)
        if value < 0 or value > self.available(): raise ValueError("Invalid refund")
        self.refunded+=value
        self.state=DepositState.REFUNDED if self.available()==0 else DepositState.PARTIAL
        return value
    def forfeit(self, reason):
        if not reason.strip(): raise ValueError("Forfeiture reason required")
        self.deduct(self.available(),"forfeiture: "+reason); self.state=DepositState.FORFEITED
        return self.deducted()
