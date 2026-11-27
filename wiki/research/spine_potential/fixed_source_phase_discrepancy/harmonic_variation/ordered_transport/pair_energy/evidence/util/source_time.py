"""Exact original-source prefix debts, with full companions, across time.

Uses only the already commissioned domain 0 <= input n <= 14.
Rounded rational enclosures keep the certificate small; no decimal is a verdict.
"""
from .energy import F,check,ceildiv
from .rows import run
import json
R=10**16

def rounded(interval):
    lo,hi=interval
    return [str(F((lo*R).__floor__(),R)),str(F((hi*R).__ceil__(),R))]

def main():
    history={}
    for n in range(15):
        rows,order,debt=run(n)
        low=high=F(0);first=[]
        for m,x,o in rows:
            lo,hi=debt[m];low+=lo;high+=hi
            if low>0 and not first:first=[m,rounded((low,high))]
            hlow,hhigh=history.setdefault((m,n%2),(F(0),F(0)))
            history[m,n%2]=(hlow+lo,hhigh+hi)
        cumulative_lower=cumulative_upper=F(0)
        first_time=[];verified=0
        max_upper=None;argmax=None
        for m,x,o in rows:
            lo,hi=history[m,n%2]
            cumulative_lower+=lo;cumulative_upper+=hi
            if cumulative_lower>0 and not first_time:
                first_time=[m,rounded((cumulative_lower,cumulative_upper))]
            if cumulative_upper<0:verified+=1
            if max_upper is None or cumulative_upper>max_upper:
                max_upper=cumulative_upper;argmax=m
        check(verified==len(rows),('every cumulative original-source prefix is negative',n,first_time))
        if n==14:
            check(first[0]==47,('first original-source cut witness',first))
            cut=sum(debt[m][0] for m,x,o in rows if m<=47)
            check(cut>F(9,10000),'source cut 47 has debt > 9/10000')
        print(json.dumps(dict(n=n,source_prefixes=len(rows),first_positive_one_time_prefix=first,
           cumulative_prefixes_certified_negative=verified,least_negative_at=argmax,
           max_cumulative_upper=str(F((max_upper*R).__ceil__(),R)))),flush=True)
