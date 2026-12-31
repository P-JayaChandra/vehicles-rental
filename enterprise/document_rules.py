"""Document numbering and retention policies."""
from datetime import date
import re
def document_number(prefix,year,sequence,width=6):
    if not re.fullmatch(r"[A-Z0-9]{2,8}",prefix): raise ValueError("invalid prefix")
    if year<2000 or sequence<1 or width<1: raise ValueError("invalid numbering values")
    return f"{prefix}-{year}-{sequence:0{width}d}"
def retention_expiry(created:date,years:int):
    if years<0: raise ValueError("retention years cannot be negative")
    try: return created.replace(year=created.year+years)
    except ValueError: return created.replace(year=created.year+years,day=28)
def should_archive(created:date,today:date,retention_days:int):
    if retention_days<0: raise ValueError("retention cannot be negative")
    return (today-created).days>=retention_days
def validate_file_name(name):
    if not name or name in {".",".."} or any(c in name for c in "/\\\0"): raise ValueError("unsafe file name")
    return name.strip()
def safe_extension(name,allowed):
    suffix=name.rsplit(".",1)[-1].lower() if "." in name else ""
    if suffix not in {x.lower().lstrip(".") for x in allowed}: raise ValueError("file type not allowed")
    return suffix
