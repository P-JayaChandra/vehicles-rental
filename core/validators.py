"""Input validation shared by web forms and import tools."""
import re
from datetime import date
from decimal import Decimal, InvalidOperation

def normalize_email(value):
    value=(value or "").strip().lower()
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+",value): raise ValueError("Enter a valid email address")
    return value

def validate_phone(value):
    value=(value or "").strip()
    if not re.fullmatch(r"[+0-9][0-9 ()-]{7,17}",value): raise ValueError("Enter a valid phone number")
    return value

def positive_decimal(value):
    try: amount=Decimal(str(value))
    except (InvalidOperation,ValueError): raise ValueError("Enter a valid amount")
    if not amount.is_finite() or amount <= 0: raise ValueError("Amount must be positive")
    return amount.quantize(Decimal("0.01"))

def rental_dates(start_text,end_text,today=None):
    try: start=date.fromisoformat(start_text); end=date.fromisoformat(end_text)
    except (TypeError,ValueError): raise ValueError("Dates must use YYYY-MM-DD")
    today=today or date.today()
    if start < today: raise ValueError("Pickup date cannot be in the past")
    if end <= start: raise ValueError("Return date must be after pickup")
    if (end-start).days > 90: raise ValueError("A rental cannot exceed 90 days")
    return start,end
