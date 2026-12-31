"""Transparent operational risk scoring."""
WEIGHTS={"late_returns":0.25,"accidents":0.30,"payment_issues":0.20,"complaints":0.15,"document_gaps":0.10}
def score_customer(metrics):
    score=0.0
    for key,weight in WEIGHTS.items():
        value=float(metrics.get(key,0))
        if value<0: raise ValueError("risk inputs cannot be negative")
        score+=min(value,10)*weight*10
    score=round(min(score,100),1)
    band="low" if score<25 else "moderate" if score<50 else "high" if score<75 else "critical"
    return {"score":score,"band":band}
def score_vehicle(age,accident_count,maintenance_overdue_days,odometer):
    if min(age,accident_count,maintenance_overdue_days,odometer)<0: raise ValueError("risk inputs cannot be negative")
    score=min(100,age*2+accident_count*12+maintenance_overdue_days*0.8+odometer/10000)
    return round(score,1)
def review_required(score,threshold=60):
    if not 0<=score<=100 or not 0<=threshold<=100: raise ValueError("score must be 0..100")
    return score>=threshold
