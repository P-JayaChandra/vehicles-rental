"""Date-range availability rules. Ranges use [pickup, return) semantics."""
from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class RentalWindow:
    start: date
    end: date
    status: str = "Confirmed"

    def __post_init__(self):
        if self.end <= self.start: raise ValueError("Invalid rental window")

def overlaps(a_start, a_end, b_start, b_end):
    return a_start < b_end and b_start < a_end

def is_available(start, end, existing_windows):
    if end <= start: return False
    blocking={"pending","confirmed"}
    return not any(w.status.lower() in blocking and overlaps(start,end,w.start,w.end) for w in existing_windows)
