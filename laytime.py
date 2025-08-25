from datetime import datetime
def calc_laytime(events):
    res=[]
    fmt="%H:%M"
    total_hrs=0
    allowed_laytime_hrs=72 
    
   
    for e in events:
        try:
            if e["start_time"] and e["end_time"]:
                start=datetime.strptime(e["start_time"], fmt)
                end=datetime.strptime(e["end_time"], fmt)
                duration=(end - start).seconds / 3600
                total_hrs+=duration
                e["duration_hours"]=round(duration, 2)
            else:
                e["duration_hours"]=0
        except:
            e["duration_hours"]=0
        res.append(e)
    
    laytime_remaining=max(0, allowed_laytime_hrs - total_hrs)
    laytime_consumed=total_hrs
    laytime_utilization=(total_hrs / allowed_laytime_hrs) * 100 if allowed_laytime_hrs > 0 else 0
    res.append({
        "Total Laytime (hrs)": round(total_hrs, 2),
        "Allowed Laytime (hrs)": allowed_laytime_hrs,
        "Laytime Remaining (hrs)": round(laytime_remaining, 2),
        "Laytime Consumed (hrs)": round(laytime_consumed, 2),
        "Laytime Utilization (%)": round(laytime_utilization, 2)
    })
    
    return res
