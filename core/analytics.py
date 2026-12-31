"""Pure analytics functions for management dashboards and reports."""
from collections import Counter, defaultdict
from decimal import Decimal

def booking_status_counts(bookings):
    return dict(Counter((b.status or "Unknown") for b in bookings))

def revenue_by_month(bookings):
    totals=defaultdict(Decimal)
    for b in bookings:
        if b.payment_status == "Paid": totals[b.created_at.strftime("%Y-%m")]+=Decimal(str(b.rental_total))
    return dict(sorted(totals.items()))

def vehicle_popularity(bookings):
    counts=Counter(b.vehicle.name for b in bookings if getattr(b,"vehicle",None))
    return sorted(counts.items(),key=lambda item:(-item[1],item[0]))

def dashboard_summary(users,vehicles,bookings):
    bookings=list(bookings)
    paid=sum((Decimal(str(b.rental_total)) for b in bookings if b.payment_status=="Paid"),Decimal("0"))
    return {"users":len(users),"vehicles":len(vehicles),"bookings":len(bookings),"paid_revenue":paid,"statuses":booking_status_counts(bookings)}
