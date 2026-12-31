"""Vehicle catalogue validation and operational rules."""
from dataclasses import dataclass
from enum import Enum
import re
class VehicleStatus(str,Enum): AVAILABLE="available"; RESERVED="reserved"; RENTED="rented"; MAINTENANCE="maintenance"; RETIRED="retired"
class VehicleCategory(str,Enum): HATCHBACK="hatchback"; SEDAN="sedan"; SUV="suv"; LUXURY="luxury"; BIKE="bike"; SCOOTER="scooter"; VAN="van"; BUS="bus"
@dataclass
class VehicleSpec:
    registration: str
    category: VehicleCategory
    seats: int
    fuel: str
    transmission: str
    daily_rate: float
    odometer: int=0
    def validate(self):
        if not re.fullmatch(r"[A-Z]{2}[- ]?[0-9]{1,2}[- ]?[A-Z]{1,3}[- ]?[0-9]{1,4}",self.registration.upper()): raise ValueError("invalid registration number")
        if self.seats<1 or self.seats>80: raise ValueError("invalid seat count")
        if self.daily_rate<=0: raise ValueError("daily rate must be positive")
        if self.odometer<0: raise ValueError("odometer cannot be negative")
        if self.fuel.lower() not in {"petrol","diesel","electric","hybrid","cng"}: raise ValueError("unsupported fuel type")
        if self.transmission.lower() not in {"manual","automatic","cvt"}: raise ValueError("unsupported transmission")
        return self

def can_transition(old: VehicleStatus,new: VehicleStatus):
    allowed={VehicleStatus.AVAILABLE:{VehicleStatus.RESERVED,VehicleStatus.MAINTENANCE,VehicleStatus.RETIRED},VehicleStatus.RESERVED:{VehicleStatus.AVAILABLE,VehicleStatus.RENTED},VehicleStatus.RENTED:{VehicleStatus.AVAILABLE,VehicleStatus.MAINTENANCE},VehicleStatus.MAINTENANCE:{VehicleStatus.AVAILABLE,VehicleStatus.RETIRED},VehicleStatus.RETIRED:set()}
    return new in allowed[old]
def transition(old,new):
    old=VehicleStatus(old); new=VehicleStatus(new)
    if not can_transition(old,new): raise ValueError(f"invalid vehicle transition: {old} -> {new}")
    return new
def fuel_efficiency(distance_km, litres):
    if distance_km<0 or litres<=0: raise ValueError("distance must be non-negative and fuel positive")
    return round(distance_km/litres,2)
def service_due(current_km,last_service_km,interval=5000):
    if min(current_km,last_service_km,interval)<0 or interval==0: raise ValueError("invalid service mileage")
    remaining=interval-(current_km-last_service_km)
    return {"due":remaining<=0,"remaining_km":max(0,remaining)}
def vehicle_age(year,current_year):
    if year<1886 or year>current_year: raise ValueError("invalid manufacture year")
    return current_year-year
