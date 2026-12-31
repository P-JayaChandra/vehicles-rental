"""Customer loyalty points, tiers, and reward redemption."""
from dataclasses import dataclass, field
from decimal import Decimal
from enum import IntEnum

class Tier(IntEnum): BRONZE=1; SILVER=2; GOLD=3; PLATINUM=4

@dataclass
class LoyaltyAccount:
    customer_id: int
    points: int=0
    lifetime_points: int=0
    ledger: list=field(default_factory=list)
    def tier(self):
        if self.lifetime_points >= 10000: return Tier.PLATINUM
        if self.lifetime_points >= 5000: return Tier.GOLD
        if self.lifetime_points >= 1500: return Tier.SILVER
        return Tier.BRONZE
    def earn(self, booking_amount, booking_id):
        amount=Decimal(str(booking_amount))
        if amount <= 0: raise ValueError("Booking amount must be positive")
        multiplier={Tier.BRONZE:1,Tier.SILVER:1.25,Tier.GOLD:1.5,Tier.PLATINUM:2}[self.tier()]
        earned=int(amount*multiplier/Decimal("100"))
        if earned: self.points+=earned; self.lifetime_points+=earned
        self.ledger.append({"kind":"earn","points":earned,"booking_id":booking_id})
        return earned
    def redeem(self, points, reward_code):
        if points <= 0 or points % 100: raise ValueError("Redeem in multiples of 100 points")
        if points > self.points: raise ValueError("Insufficient points")
        if not reward_code.strip(): raise ValueError("Reward code is required")
        self.points-=points; self.ledger.append({"kind":"redeem","points":-points,"reward":reward_code})
        return Decimal(points)/Decimal("100")
    def adjust(self, points, reason, operator):
        if not reason.strip() or not operator: raise ValueError("Audit details are required")
        if self.points+points < 0: raise ValueError("Adjustment would make balance negative")
        self.points+=points; self.ledger.append({"kind":"adjustment","points":points,"reason":reason,"operator":operator})
    def statement(self): return list(self.ledger)
