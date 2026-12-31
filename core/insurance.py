"""Insurance policy lifecycle and rental coverage calculations."""
from dataclasses import dataclass, asdict
from datetime import date
from decimal import Decimal
from enum import Enum

class PolicyState(str, Enum):
    DRAFT="draft"; ACTIVE="active"; SUSPENDED="suspended"; EXPIRED="expired"; CLAIMED="claimed"

@dataclass
class InsurancePolicy:
    policy_id: str
    vehicle_id: int
    provider: str
    coverage_limit: Decimal
    deductible: Decimal
    starts_on: date
    ends_on: date
    state: PolicyState = PolicyState.DRAFT
    claim_total: Decimal = Decimal("0")

    def validate(self):
        if not self.policy_id.strip() or not self.provider.strip(): raise ValueError("Policy identity is required")
        if self.coverage_limit <= 0 or self.deductible < 0: raise ValueError("Invalid coverage amounts")
        if self.ends_on < self.starts_on: raise ValueError("Policy end precedes start")
        if self.deductible > self.coverage_limit: raise ValueError("Deductible exceeds coverage")
        return self

    def activate(self, today=None):
        today=today or date.today(); self.validate()
        if self.state not in (PolicyState.DRAFT, PolicyState.SUSPENDED): raise ValueError("Policy cannot be activated")
        if not self.starts_on <= today <= self.ends_on: raise ValueError("Policy is outside its coverage period")
        self.state=PolicyState.ACTIVE; return self

    def suspend(self):
        if self.state != PolicyState.ACTIVE: raise ValueError("Only active policies can be suspended")
        self.state=PolicyState.SUSPENDED; return self

    def record_claim(self, amount):
        amount=Decimal(str(amount))
        if self.state != PolicyState.ACTIVE: raise ValueError("Policy is not active")
        if amount <= 0: raise ValueError("Claim amount must be positive")
        payable=max(Decimal("0"), amount-self.deductible)
        if self.claim_total+payable > self.coverage_limit: raise ValueError("Coverage limit exceeded")
        self.claim_total += payable; self.state=PolicyState.CLAIMED
        return {"approved": payable, "customer_excess": min(amount,self.deductible), "remaining": self.coverage_limit-self.claim_total}

    def expire(self, today=None):
        if (today or date.today()) > self.ends_on and self.state != PolicyState.CLAIMED: self.state=PolicyState.EXPIRED
        return self

    def to_dict(self):
        result=asdict(self); result["state"]=self.state.value
        return result

def coverage_for_rental(policy, pickup, dropoff):
    policy.validate()
    if pickup < policy.starts_on or dropoff > policy.ends_on: return False
    return policy.state == PolicyState.ACTIVE
