"""Fleet capacity planning helpers."""
from dataclasses import dataclass
@dataclass(frozen=True)
class CapacitySnapshot:
    total:int
    available:int
    reserved:int
    rented:int
    maintenance:int
    def validate(self):
        values=(self.total,self.available,self.reserved,self.rented,self.maintenance)
        if any(v<0 for v in values): raise ValueError("fleet counts cannot be negative")
        if sum(values[1:])>self.total: raise ValueError("fleet status counts exceed total")
        return self
    @property
    def idle(self): return self.total-self.available-self.reserved-self.rented-self.maintenance
    @property
    def active(self): return self.reserved+self.rented
    @property
    def availability_percent(self): return round(self.available/self.total*100,2) if self.total else 0.0
    @property
    def maintenance_percent(self): return round(self.maintenance/self.total*100,2) if self.total else 0.0
def recommended_fleet_size(peak_daily_demand,target_utilization=0.75):
    if peak_daily_demand<0 or not 0<target_utilization<=1: raise ValueError("invalid demand or utilization")
    import math
    return math.ceil(peak_daily_demand/target_utilization)
def shortage(snapshot,required):
    snapshot.validate()
    if required<0: raise ValueError("required cannot be negative")
    return max(0,required-snapshot.available)
