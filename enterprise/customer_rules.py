"""Customer profile, document and account eligibility rules."""
import re
from datetime import date
EMAIL=re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
PHONE=re.compile(r"^\+?[0-9]{10,15}$")
def normalize_email(value):
    value=value.strip().lower()
    if not EMAIL.fullmatch(value): raise ValueError("invalid email address")
    return value
def normalize_phone(value):
    cleaned=re.sub(r"[\s()-]","",value)
    if not PHONE.fullmatch(cleaned): raise ValueError("invalid phone number")
    return cleaned
def validate_password(value):
    errors=[]
    if len(value)<10: errors.append("at least 10 characters")
    if not re.search(r"[A-Z]",value): errors.append("one uppercase letter")
    if not re.search(r"[a-z]",value): errors.append("one lowercase letter")
    if not re.search(r"[0-9]",value): errors.append("one digit")
    if not re.search(r"[^A-Za-z0-9]",value): errors.append("one special character")
    if errors: raise ValueError("password needs "+", ".join(errors))
    return True
def age_on(birth_date: date,as_of: date):
    if birth_date>as_of: raise ValueError("birth date cannot be in future")
    return as_of.year-birth_date.year-((as_of.month,as_of.day)<(birth_date.month,birth_date.day))
def document_expired(expiry: date,today: date): return expiry<today
def profile_completeness(profile,required_fields):
    required=list(required_fields)
    filled=sum(bool(profile.get(field)) for field in required)
    return {"filled":filled,"required":len(required),"percent":round(100*filled/len(required),1) if required else 100.0}
def mask_identifier(value,visible=4):
    if visible<0: raise ValueError("visible count cannot be negative")
    return "*"*max(0,len(value)-visible)+value[-visible:] if visible else "*"*len(value)
