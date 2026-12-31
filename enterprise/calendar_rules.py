"""Calendar and rental-period rules."""
from __future__ import annotations
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from typing import Iterable

@dataclass(frozen=True)
class RentalPeriod:
    start: date
    end: date
    def __post_init__(self):
        if self.end < self.start: raise ValueError("end date cannot precede start date")
    @property
    def days(self): return (self.end-self.start).days + 1
    def overlaps(self, other): return self.start <= other.end and other.start <= self.end
    def contains(self, day): return self.start <= day <= self.end
    def weekdays(self):
        current=self.start
        while current <= self.end:
            if current.weekday() < 5: yield current
            current += timedelta(days=1)
    def weekends(self):
        current=self.start
        while current <= self.end:
            if current.weekday() >= 5: yield current
            current += timedelta(days=1)

def parse_date(value: str) -> date:
    for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y"):
        try: return datetime.strptime(value, fmt).date()
        except ValueError: pass
    raise ValueError("date must use YYYY-MM-DD, DD-MM-YYYY or DD/MM/YYYY")

def business_days(start: date, end: date, holidays: Iterable[date]=()) -> int:
    blocked=set(holidays); total=0; day=start
    while day <= end:
        total += day.weekday()<5 and day not in blocked
        day += timedelta(days=1)
    return total

def month_bounds(year: int, month: int):
    if not 1 <= month <= 12: raise ValueError("invalid month")
    first=date(year,month,1)
    nxt=date(year+1,1,1) if month==12 else date(year,month+1,1)
    return first,nxt-timedelta(days=1)

def due_date(start: date, duration_days: int) -> date:
    if duration_days < 1: raise ValueError("duration must be positive")
    return start+timedelta(days=duration_days-1)

def late_days(due: date, returned: date) -> int: return max(0,(returned-due).days)

def split_period(period: RentalPeriod, chunk_days: int):
    if chunk_days < 1: raise ValueError("chunk_days must be positive")
    cursor=period.start
    while cursor <= period.end:
        finish=min(period.end,cursor+timedelta(days=chunk_days-1))
        yield RentalPeriod(cursor,finish); cursor=finish+timedelta(days=1)
