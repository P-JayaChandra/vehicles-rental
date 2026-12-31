"""Rental incident intake, severity triage, and resolution workflow."""
from dataclasses import dataclass,field
from datetime import datetime
from enum import IntEnum,Enum
class Severity(IntEnum): LOW=1; MODERATE=2; HIGH=3; CRITICAL=4
class IncidentStatus(str,Enum): OPEN="open"; INVESTIGATING="investigating"; RESOLVED="resolved"; REJECTED="rejected"
@dataclass
class Incident:
    incident_id:str; booking_id:int; reporter_id:int; category:str; description:str
    severity:Severity=Severity.LOW; status:IncidentStatus=IncidentStatus.OPEN
    evidence:list=field(default_factory=list); timeline:list=field(default_factory=list)
    def __post_init__(self):
        if not all([self.incident_id,self.category.strip(),self.description.strip()]): raise ValueError("Incident details required")
        self.timeline.append({"status":self.status.value,"at":datetime.utcnow().isoformat()})
    def attach_evidence(self,uri,kind):
        if not uri or kind not in {"photo","document","video","statement"}: raise ValueError("Unsupported evidence")
        self.evidence.append({"uri":uri,"kind":kind,"added_at":datetime.utcnow().isoformat()})
    def assign_severity(self,severity,assessor):
        if self.status in (IncidentStatus.RESOLVED,IncidentStatus.REJECTED): raise ValueError("Closed incident")
        self.severity=Severity(severity); self.timeline.append({"event":"severity","value":self.severity.name,"assessor":assessor})
    def transition(self,status,actor,note):
        allowed={IncidentStatus.OPEN:{IncidentStatus.INVESTIGATING,IncidentStatus.REJECTED},IncidentStatus.INVESTIGATING:{IncidentStatus.RESOLVED,IncidentStatus.REJECTED},IncidentStatus.RESOLVED:set(),IncidentStatus.REJECTED:set()}
        status=IncidentStatus(status)
        if status not in allowed[self.status]: raise ValueError("Invalid incident transition")
        if not actor or not note.strip(): raise ValueError("Resolution note and actor required")
        self.status=status; self.timeline.append({"status":status.value,"actor":actor,"note":note,"at":datetime.utcnow().isoformat()})
        return self
