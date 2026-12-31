"""Vehicle maintenance scheduling and due-date calculations."""
from dataclasses import dataclass
from datetime import date

@dataclass(frozen=True)
class MaintenanceRecord:
    vehicle_id: int
    description: str
    due_date: date
    completed: bool=False

def maintenance_state(record,today=None):
    today=today or date.today()
    if record.completed: return "Completed"
    if record.due_date < today: return "Overdue"
    if (record.due_date-today).days <= 7: return "Due soon"
    return "Scheduled"
