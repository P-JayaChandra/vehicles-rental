"""Branch, pickup-point, and service-area validation."""
from dataclasses import dataclass,field
import math
@dataclass(frozen=True)
class GeoPoint:
    latitude:float; longitude:float
    def __post_init__(self):
        if not -90 <= self.latitude <= 90 or not -180 <= self.longitude <= 180: raise ValueError("Coordinates out of range")
    def distance_km(self,other):
        r=6371.0088; p1=math.radians(self.latitude); p2=math.radians(other.latitude)
        dp=math.radians(other.latitude-self.latitude); dl=math.radians(other.longitude-self.longitude)
        a=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
        return 2*r*math.asin(math.sqrt(a))
@dataclass
class RentalLocation:
    location_id:int; name:str; address:str; point:GeoPoint; active:bool=True
    service_radius_km:float=25; vehicle_ids:set=field(default_factory=set)
    def supports(self,point): return self.active and self.point.distance_km(point)<=self.service_radius_km
    def add_vehicle(self,vehicle_id):
        if not self.active: raise ValueError("Inactive branch")
        self.vehicle_ids.add(int(vehicle_id))
    def remove_vehicle(self,vehicle_id): self.vehicle_ids.discard(int(vehicle_id))
    def nearby(self,locations,point,limit=5):
        candidates=[(x.point.distance_km(point),x) for x in locations if x.active and x.supports(point)]
        return [x for _,x in sorted(candidates,key=lambda pair:pair[0])[:limit]]
def validate_route_stops(stops,max_distance_km=1000):
    if len(stops)<2: raise ValueError("A route needs at least two stops")
    total=sum(a.distance_km(b) for a,b in zip(stops,stops[1:]))
    if total>max_distance_km: raise ValueError("Route exceeds supported distance")
    return total
