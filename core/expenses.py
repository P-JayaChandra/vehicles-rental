"""Operating expense capture, categorisation, and cost reporting."""
from dataclasses import dataclass,field
from datetime import date
from decimal import Decimal
from enum import Enum
class ExpenseCategory(str,Enum): FUEL="fuel"; REPAIR="repair"; CLEANING="cleaning"; INSURANCE="insurance"; TAX="tax"; TOLL="toll"; OTHER="other"
@dataclass
class Expense:
    expense_id:str; vehicle_id:int|None; category:ExpenseCategory; amount:Decimal; incurred_on:date; vendor:str; reference:str=""
    def __post_init__(self):
        self.amount=Decimal(str(self.amount))
        if self.amount<=0 or not self.vendor.strip(): raise ValueError("Expense amount and vendor required")
@dataclass
class ExpenseBook:
    entries:list=field(default_factory=list)
    def add(self,expense):
        if any(x.expense_id==expense.expense_id for x in self.entries): raise ValueError("Duplicate expense id")
        self.entries.append(expense); return expense
    def total(self,start=None,end=None,category=None):
        values=[x.amount for x in self.entries if (start is None or x.incurred_on>=start) and (end is None or x.incurred_on<=end) and (category is None or x.category==category)]
        return sum(values,Decimal("0"))
    def by_category(self,start=None,end=None):
        result={c:Decimal("0") for c in ExpenseCategory}
        for item in self.entries:
            if (start is None or item.incurred_on>=start) and (end is None or item.incurred_on<=end): result[item.category]+=item.amount
        return result
    def vehicle_cost(self,vehicle_id): return sum((x.amount for x in self.entries if x.vehicle_id==vehicle_id),Decimal("0"))
    def remove(self,expense_id,reason):
        if not reason.strip(): raise ValueError("Removal reason required")
        for i,item in enumerate(self.entries):
            if item.expense_id==expense_id: return self.entries.pop(i)
        raise KeyError(expense_id)
