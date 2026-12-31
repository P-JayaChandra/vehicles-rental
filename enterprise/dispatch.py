"""Pickup and drop-off dispatch planning."""
from dataclasses import dataclass
from datetime import datetime
@dataclass(frozen=True)
class DispatchJob:
    booking_id:int
    vehicle_id:int
    scheduled_at:datetime
    duration_minutes:int
    priority:int=0
    def validate(self):
        if self.booking_id<1 or self.vehicle_id<1 or self.duration_minutes<1: raise ValueError("invalid dispatch job")
        return self
    @property
    def finish_at(self):
        from datetime import timedelta
        return self.scheduled_at+timedelta(minutes=self.duration_minutes)
def overlaps(a:DispatchJob,b:DispatchJob):
    return a.vehicle_id==b.vehicle_id and a.scheduled_at<b.finish_at and b.scheduled_at<a.finish_at
def order_jobs(jobs): return sorted(jobs,key=lambda j:(-j.priority,j.scheduled_at,j.booking_id))
def available_slot(jobs,vehicle_id,start,duration_minutes):
    from datetime import timedelta
    if duration_minutes<1: raise ValueError("duration must be positive")
    candidate=start
    for job in sorted((j for j in jobs if j.vehicle_id==vehicle_id),key=lambda j:j.scheduled_at):
        finish=candidate+timedelta(minutes=duration_minutes)
        if finish<=job.scheduled_at: return candidate
        if candidate<job.finish_at: candidate=job.finish_at
    return candidate
