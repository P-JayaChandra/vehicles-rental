"""Operational metrics and performance indicators."""
from statistics import mean,median

def utilization(rented_days,available_days):
    if available_days<0 or rented_days<0 or rented_days>available_days: raise ValueError("invalid utilization inputs")
    return round(100*rented_days/available_days,2) if available_days else 0.0
def average_daily_rate(revenue,rental_days):
    if revenue<0 or rental_days<0: raise ValueError("values cannot be negative")
    return round(revenue/rental_days,2) if rental_days else 0.0
def revenue_per_vehicle(revenue,vehicle_count):
    if revenue<0 or vehicle_count<0: raise ValueError("values cannot be negative")
    return round(revenue/vehicle_count,2) if vehicle_count else 0.0
def cancellation_rate(cancelled,total):
    if min(cancelled,total)<0 or cancelled>total: raise ValueError("invalid booking counts")
    return round(100*cancelled/total,2) if total else 0.0
def summarize(values):
    data=list(values)
    if not data: return {"count":0,"sum":0,"mean":0,"median":0,"min":None,"max":None}
    return {"count":len(data),"sum":sum(data),"mean":round(mean(data),2),"median":median(data),"min":min(data),"max":max(data)}
def percentile(values,percent):
    data=sorted(values)
    if not data: raise ValueError("values cannot be empty")
    if not 0<=percent<=100: raise ValueError("percentile must be 0..100")
    position=(len(data)-1)*percent/100; low=int(position); high=min(low+1,len(data)-1)
    return data[low]+(data[high]-data[low])*(position-low)
def growth_rate(previous,current):
    if previous==0: return None if current else 0.0
    return round((current-previous)/abs(previous)*100,2)
def moving_average(values,window):
    if window<1: raise ValueError("window must be positive")
    data=list(values)
    return [round(sum(data[i-window+1:i+1])/window,2) for i in range(window-1,len(data))]
