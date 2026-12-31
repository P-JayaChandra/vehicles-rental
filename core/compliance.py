"""Operational compliance checklist and evidence register."""
from dataclasses import dataclass,field
from datetime import date
from enum import Enum
class CheckState(str,Enum): OPEN="open"; PASS="pass"; FAIL="fail"; WAIVED="waived"
@dataclass
class ComplianceCheck:
    code:str; title:str; due_on:date; owner:str; state:CheckState=CheckState.OPEN
    evidence:list=field(default_factory=list); notes:str=""
    def complete(self,state,reviewer,notes):
        state=CheckState(state)
        if state==CheckState.OPEN: raise ValueError("Completion state required")
        if not reviewer or not notes.strip(): raise ValueError("Reviewer and notes required")
        if state==CheckState.PASS and not self.evidence: raise ValueError("Passing check requires evidence")
        self.state=state; self.notes=notes; return self
    def attach(self,reference,description):
        if not reference or not description.strip(): raise ValueError("Evidence details required")
        self.evidence.append({"reference":reference,"description":description,"added_on":str(date.today())})
@dataclass
class ComplianceRegister:
    checks:dict=field(default_factory=dict)
    def add(self,check):
        if check.code in self.checks: raise ValueError("Duplicate compliance code")
        self.checks[check.code]=check
    def overdue(self,as_of=None):
        as_of=as_of or date.today()
        return [c for c in self.checks.values() if c.due_on<as_of and c.state in (CheckState.OPEN,CheckState.FAIL)]
    def score(self):
        if not self.checks: return 100.0
        passed=sum(c.state==CheckState.PASS for c in self.checks.values())
        return round(100*passed/len(self.checks),2)
    def summary(self):
        return {state.value:sum(c.state==state for c in self.checks.values()) for state in CheckState}
