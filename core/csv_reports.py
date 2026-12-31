"""CSV report generation without external services."""
import csv
from io import StringIO

def bookings_csv(bookings):
    output=StringIO(); writer=csv.writer(output)
    writer.writerow(["Booking code","Customer","Email","Vehicle","Pickup","Return","Days","Amount","Status","Payment"])
    for b in bookings:
        writer.writerow([b.booking_code,b.customer.name,b.customer.email,b.vehicle.name,b.start_date.isoformat(),b.end_date.isoformat(),b.days,str(b.total_amount),b.status,b.payment_status])
    return output.getvalue()

def vehicles_csv(vehicles):
    output=StringIO(); writer=csv.writer(output)
    writer.writerow(["ID","Name","Brand","Category","Fuel","Transmission","Seats","Daily rate","Active"])
    for v in vehicles: writer.writerow([v.id,v.name,v.brand,v.category,v.fuel,v.transmission,v.seats,str(v.daily_rate),v.active])
    return output.getvalue()
