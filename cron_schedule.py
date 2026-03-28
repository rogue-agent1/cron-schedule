#!/usr/bin/env python3
"""cron_schedule - Cron expression scheduler with next-run calculation."""
import sys
from datetime import datetime,timedelta
def parse_field(s,mn,mx):
    vals=set()
    for part in s.split(","):
        step=1
        if "/" in part:part,step=part.split("/");step=int(step)
        if part=="*":vals.update(range(mn,mx+1,step))
        elif "-" in part:a,b=part.split("-");vals.update(range(int(a),int(b)+1,step))
        else:vals.add(int(part))
    return sorted(vals)
def next_runs(expr,n=5,after=None):
    parts=expr.split();
    if len(parts)!=5:raise ValueError("Need 5 fields")
    ranges=[(0,59),(0,23),(1,31),(1,12),(0,6)]
    fields=[parse_field(p,*r) for p,r in zip(parts,ranges)]
    dt=(after or datetime.now()).replace(second=0,microsecond=0)+timedelta(minutes=1)
    results=[]
    for _ in range(525960):
        if(dt.minute in fields[0] and dt.hour in fields[1] and dt.day in fields[2] and
           dt.month in fields[3] and dt.weekday() in[(d-1)%7 for d in fields[4]] if 0 not in fields[4] else True):
            results.append(dt)
            if len(results)>=n:break
        dt+=timedelta(minutes=1)
    return results
if __name__=="__main__":
    if len(sys.argv)<2:print("Usage: cron_schedule.py 'expr' [count]");sys.exit(1)
    expr=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else 5
    for dt in next_runs(expr,n):print(dt.strftime("%Y-%m-%d %H:%M"))
