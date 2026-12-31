"""Rental agreement terms, signatures, and amendment tracking."""
from dataclasses import dataclass,field
from datetime import datetime
from enum import Enum
class ContractStatus(str,Enum): PREPARED="prepared"; CUSTOMER_SIGNED="customer_signed"; ACTIVE="active"; CLOSED="closed"; CANCELLED="cancelled"
@dataclass
class Contract:
    contract_id:str; booking_id:int; customer_id:int; terms_version:str; terms_text:str
    status:ContractStatus=ContractStatus.PREPARED; signatures:dict=field(default_factory=dict); amendments:list=field(default_factory=list)
    def sign(self,party,signer,accepted,signature_hash):
        if self.status in (ContractStatus.CLOSED,ContractStatus.CANCELLED): raise ValueError("Contract is closed")
        if party not in {"customer","operator"} or not signer: raise ValueError("Invalid signer")
        if not accepted: raise ValueError("Terms must be accepted")
        if not signature_hash or len(signature_hash)<16: raise ValueError("Signature evidence missing")
        self.signatures[party]={"signer":signer,"hash":signature_hash,"at":datetime.utcnow().isoformat()}
        if "customer" in self.signatures: self.status=ContractStatus.CUSTOMER_SIGNED
        if {"customer","operator"}.issubset(self.signatures): self.status=ContractStatus.ACTIVE
        return self.status
    def amend(self,version,text,approved_by):
        if self.status!=ContractStatus.ACTIVE: raise ValueError("Only active contracts can be amended")
        if not version or not text.strip() or not approved_by: raise ValueError("Amendment details required")
        self.amendments.append({"from":self.terms_version,"to":version,"text":text,"approved_by":approved_by})
        self.terms_version=version; self.terms_text=text; self.signatures.clear(); self.status=ContractStatus.PREPARED
    def close(self,closed_by,condition_report):
        if self.status!=ContractStatus.ACTIVE: raise ValueError("Contract is not active")
        if not closed_by or not condition_report.strip(): raise ValueError("Closure report required")
        self.status=ContractStatus.CLOSED; return {"closed_by":closed_by,"report":condition_report,"at":datetime.utcnow().isoformat()}
