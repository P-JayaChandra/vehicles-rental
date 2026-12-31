"""Driver eligibility and licence verification rules."""
from dataclasses import dataclass,field
from datetime import date
from enum import Enum
class Verification(str,Enum): PENDING="pending"; VERIFIED="verified"; REJECTED="rejected"; EXPIRED="expired"
@dataclass
class DriverProfile:
    customer_id:int; full_name:str; date_of_birth:date; licence_number:str
    licence_expiry:date; categories:set=field(default_factory=set)
    verification:Verification=Verification.PENDING; violations:int=0
    def age_on(self,day=None):
        day=day or date.today(); return day.year-self.date_of_birth.year-((day.month,day.day)<(self.date_of_birth.month,self.date_of_birth.day))
    def verify(self,reviewer,approved,notes=""):
        if not reviewer: raise ValueError("Reviewer required")
        self.verification=Verification.VERIFIED if approved else Verification.REJECTED
        return {"reviewer":reviewer,"approved":approved,"notes":notes}
    def eligible(self,vehicle_category,day=None,minimum_age=21):
        day=day or date.today()
        return self.verification==Verification.VERIFIED and self.age_on(day)>=minimum_age and self.licence_expiry>=day and vehicle_category in self.categories and self.violations<5
    def add_violation(self,points,reason):
        if points<=0 or not reason.strip(): raise ValueError("Valid violation details required")
        self.violations+=points
        return self.violations
    def renew_licence(self,new_number,new_expiry):
        if new_expiry<=date.today() or not new_number.strip(): raise ValueError("Invalid renewed licence")
        self.licence_number=new_number; self.licence_expiry=new_expiry; self.verification=Verification.PENDING
