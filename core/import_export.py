"""CSV import validation helpers."""
import csv
from decimal import Decimal

def read_vehicle_rows(file_obj):
    reader=csv.DictReader(file_obj); required={"name","brand","category","daily_rate"}
    if not required.issubset(set(reader.fieldnames or [])): raise ValueError("CSV is missing required columns")
    for number,row in enumerate(reader,2):
        if row["category"] not in {"Car","Bike"}: raise ValueError(f"Row {number}: category must be Car or Bike")
        rate=Decimal(row["daily_rate"])
        if rate <= 0: raise ValueError(f"Row {number}: daily_rate must be positive")
        yield {**row,"daily_rate":rate}
