"""Preventive maintenance scheduling and work-order rules."""
from dataclasses import dataclass
from datetime import date
from enum import Enum
class WorkOrderStatus(str,Enum): OPEN="open"; ASSIGNED="assigned"; IN_PROGRESS="in_progress"; WAITING_PARTS="waiting_parts"; DONE="done"; CANCELLED="cancelled"
FLOW={WorkOrderStatus.OPEN:{WorkOrderStatus.ASSIGNED,WorkOrderStatus.CANCELLED},WorkOrderStatus.ASSIGNED:{WorkOrderStatus.IN_PROGRESS,WorkOrderStatus.CANCELLED},WorkOrderStatus.IN_PROGRESS:{WorkOrderStatus.WAITING_PARTS,WorkOrderStatus.DONE},WorkOrderStatus.WAITING_PARTS:{WorkOrderStatus.IN_PROGRESS,WorkOrderStatus.CANCELLED},WorkOrderStatus.DONE:set(),WorkOrderStatus.CANCELLED:set()}
def move_work_order(old,new):
    old=WorkOrderStatus(old); new=WorkOrderStatus(new)
    if new not in FLOW[old]: raise ValueError("invalid work-order transition")
    return new
@dataclass(frozen=True)
class ServiceInterval:
    days: int|None=None
    kilometres: int|None=None
    def due(self,last_date,current_date,last_km,current_km):
        by_date=self.days is not None and (current_date-last_date).days>=self.days
        by_distance=self.kilometres is not None and current_km-last_km>=self.kilometres
        return bool(by_date or by_distance)
def prioritize(severity,vehicle_age_years,days_off_road):
    if severity not in {"low","medium","high","critical"}: raise ValueError("unknown severity")
    return {"low":10,"medium":30,"high":60,"critical":90}[severity]+min(vehicle_age_years,20)+min(days_off_road,30)
def estimate_downtime(labour_hours,parts_wait_days,inspection_days=1):
    if min(labour_hours,parts_wait_days,inspection_days)<0: raise ValueError("durations cannot be negative")
    return round(labour_hours/8+parts_wait_days+inspection_days,2)
def maintenance_cost(labour_hours,hourly_rate,parts,outsourced=0):
    values=[labour_hours,hourly_rate,parts,outsourced]
    if any(x<0 for x in values): raise ValueError("cost values cannot be negative")
    return round(labour_hours*hourly_rate+parts+outsourced,2)
