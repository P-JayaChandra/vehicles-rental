"""Fleet lifecycle, odometer tracking, and vehicle availability state."""
from dataclasses import dataclass,field
from datetime import datetime
from enum import Enum
class FleetState(str,Enum): AVAILABLE="available"; RESERVED="reserved"; RENTED="rented"; MAINTENANCE="maintenance"; RETIRED="retired"
@dataclass
class VehicleRecord:
    vehicle_id:int; registration:str; make:str; model:str; year:int; odometer:int=0
    state:FleetState=FleetState.AVAILABLE; history:list=field(default_factory=list)
    def __post_init__(self):
        self.registration=self.registration.upper().strip()
        if not self.registration or not self.make.strip() or not self.model.strip(): raise ValueError("Vehicle identity incomplete")
        if self.year < 1950 or self.year > datetime.now().year+1: raise ValueError("Invalid model year")
        if self.odometer < 0: raise ValueError("Invalid odometer")
    def transition(self,new_state,actor,reason):
        allowed={FleetState.AVAILABLE:{FleetState.RESERVED,FleetState.MAINTENANCE,FleetState.RETIRED},FleetState.RESERVED:{FleetState.AVAILABLE,FleetState.RENTED},FleetState.RENTED:{FleetState.AVAILABLE,FleetState.MAINTENANCE},FleetState.MAINTENANCE:{FleetState.AVAILABLE,FleetState.RETIRED},FleetState.RETIRED:set()}
        if new_state not in allowed[self.state]: raise ValueError(f"Transition {self.state} -> {new_state} denied")
        if not actor or not reason.strip(): raise ValueError("Actor and reason are required")
        old=self.state; self.state=new_state
        self.history.append({"from":old.value,"to":new_state.value,"actor":actor,"reason":reason,"at":datetime.utcnow().isoformat()})
        return self
    def update_odometer(self,reading,recorded_by):
        if reading < self.odometer: raise ValueError("Odometer cannot move backwards")
        if reading-self.odometer > 5000: raise ValueError("Unusually large mileage jump; verify reading")
        self.history.append({"event":"odometer","from":self.odometer,"to":reading,"actor":recorded_by})
        self.odometer=reading; return reading
    def can_be_booked(self): return self.state==FleetState.AVAILABLE
