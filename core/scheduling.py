"""Staff shift planning and booking workload allocation."""
from dataclasses import dataclass,field
from datetime import datetime
@dataclass(frozen=True)
class Shift:
    staff_id:int; starts_at:datetime; ends_at:datetime; branch_id:int
    def __post_init__(self):
        if self.ends_at<=self.starts_at: raise ValueError("Shift end must follow start")
@dataclass
class Roster:
    shifts:list=field(default_factory=list)
    def assign(self,shift):
        for current in self.shifts:
            if current.staff_id==shift.staff_id and current.starts_at<shift.ends_at and shift.starts_at<current.ends_at: raise ValueError("Staff shift overlap")
        self.shifts.append(shift); self.shifts.sort(key=lambda x:x.starts_at); return shift
    def remove(self,staff_id,starts_at):
        before=len(self.shifts); self.shifts=[s for s in self.shifts if not(s.staff_id==staff_id and s.starts_at==starts_at)]
        return before-len(self.shifts)
    def available_staff(self,branch_id,at):
        busy={s.staff_id for s in self.shifts if s.branch_id==branch_id and s.starts_at<=at<s.ends_at}
        assigned={s.staff_id for s in self.shifts if s.branch_id==branch_id}
        return sorted(assigned-busy)
    def workload(self,staff_id):
        return sum((s.ends_at-s.starts_at).total_seconds()/3600 for s in self.shifts if s.staff_id==staff_id)
    def branch_schedule(self,branch_id,start,end):
        return [s for s in self.shifts if s.branch_id==branch_id and s.starts_at<end and s.ends_at>start]
