"""Booking lifecycle, eligibility and cancellation calculations."""
from enum import Enum
from datetime import date
class BookingStatus(str,Enum): PENDING="pending"; CONFIRMED="confirmed"; ACTIVE="active"; COMPLETED="completed"; CANCELLED="cancelled"; REJECTED="rejected"
_TRANSITIONS={BookingStatus.PENDING:{BookingStatus.CONFIRMED,BookingStatus.CANCELLED,BookingStatus.REJECTED},BookingStatus.CONFIRMED:{BookingStatus.ACTIVE,BookingStatus.CANCELLED},BookingStatus.ACTIVE:{BookingStatus.COMPLETED},BookingStatus.COMPLETED:set(),BookingStatus.CANCELLED:set(),BookingStatus.REJECTED:set()}
def transition(old,new):
    old=BookingStatus(old); new=BookingStatus(new)
    if new not in _TRANSITIONS[old]: raise ValueError("booking status transition not allowed")
    return new
def validate_period(start: date,end: date,today: date):
    if start<today: raise ValueError("booking cannot start in the past")
    if end<start: raise ValueError("end date must not precede start date")
    if (end-start).days>90: raise ValueError("booking duration exceeds 90 days")
    return (end-start).days+1
def cancellation_refund(total,days_before_start,policy=None):
    policy=policy or ((7,100),(3,75),(1,50),(0,0))
    rate=next((rate for cutoff,rate in policy if days_before_start>=cutoff),0)
    if total<0: raise ValueError("total cannot be negative")
    return round(total*rate/100,2)
def extension_total(daily_rate,extra_days,service_fee=0):
    if daily_rate<0 or extra_days<1 or service_fee<0: raise ValueError("invalid extension values")
    return round(daily_rate*extra_days+service_fee,2)
def calculate_late_fee(daily_rate,late_days,rate=1.5):
    if daily_rate<0 or late_days<0 or rate<0: raise ValueError("invalid late fee inputs")
    return round(daily_rate*late_days*rate,2)
def eligible_driver(age,license_years,minimum_age=21,minimum_experience=1):
    return age>=minimum_age and license_years>=minimum_experience
def booking_reference(sequence,year):
    if sequence<1: raise ValueError("sequence must be positive")
    return f"VLR-{year}-{sequence:07d}"
