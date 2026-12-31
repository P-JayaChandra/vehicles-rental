"""Booking lifecycle rules."""
ALLOWED={"Pending":{"Confirmed","Cancelled"},"Confirmed":{"Completed","Cancelled"},"Cancelled":set(),"Completed":set()}
def transition_booking(current,target):
    if target not in ALLOWED.get(current,set()): raise ValueError(f"Transition {current} -> {target} is not allowed")
    return target
