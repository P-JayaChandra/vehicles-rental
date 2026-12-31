"""Customer service quality and SLA measurement."""
from datetime import datetime, timedelta
def response_minutes(opened:datetime,responded:datetime):
    if responded<opened: raise ValueError("response precedes ticket creation")
    return round((responded-opened).total_seconds()/60,2)
def resolution_hours(opened:datetime,resolved:datetime):
    if resolved<opened: raise ValueError("resolution precedes ticket creation")
    return round((resolved-opened).total_seconds()/3600,2)
def sla_met(opened:datetime,closed:datetime,limit_hours:int,paused_hours=0):
    if limit_hours<0 or paused_hours<0: raise ValueError("SLA durations cannot be negative")
    elapsed=(closed-opened).total_seconds()/3600-paused_hours
    return elapsed<=limit_hours
def satisfaction_score(ratings):
    values=list(ratings)
    if any(not 1<=x<=5 for x in values): raise ValueError("ratings must be from 1 to 5")
    return round(sum(values)/len(values),2) if values else 0.0
def nps_score(promoters,detractors,total):
    if min(promoters,detractors,total)<0 or promoters+detractors>total: raise ValueError("invalid response counts")
    return round((promoters-detractors)*100/total,1) if total else 0.0
def escalation_level(age_hours,priority):
    if age_hours<0: raise ValueError("age cannot be negative")
    limits={"low":72,"normal":24,"high":8,"urgent":1}
    if priority not in limits: raise ValueError("unknown priority")
    return "escalate" if age_hours>limits[priority] else "within_sla"
