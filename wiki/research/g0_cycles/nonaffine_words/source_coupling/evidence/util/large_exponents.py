"""Exact modular exponent selection and complete native pair descents."""
import json
import sys
from math import gcd
from pathlib import Path
EVIDENCE = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(EVIDENCE / 'util'))
from arithmetic import conductor, literal, oddpart, step

def run():
    d=2428309
    p=186793
    w=[1,2,1,2,1,2,2,1,1,2,2,2,1,1,3]
    xs=literal(w,d)
    logs={}
    a=1
    while a not in logs:
        logs[a]=len(logs)
        a=2*a%p
    if a != 1:
        raise ValueError('power orbit')
    candidates=[]
    for i,x in enumerate(xs):
        for j,y in enumerate(xs):
            if i == j:
                continue
            for sign in [-1,1]:
                q=(-sign*y*pow(x,-1,p))%p
                if q in logs:
                    candidates.append((logs[q],i,j,sign))
    def test(candidate):
        r,i,j,sign=candidate
        z=oddpart(abs((xs[i]<<r)+sign*xs[j]))
        g=gcd(z,d)
        if g <= 1:
            raise ValueError('no cancellation')
        # Scale by the exact common gcd, then run the conjugate literal forcing.
        dd=d//g
        zz=z//g
        seen={}
        path=[]
        clock=[]
        while zz not in seen:
            if len(path) >= 100000 or zz.bit_length()>100000:
                raise ValueError('explicit trajectory guard exhausted')
            seen[zz]=len(path)
            path.append(zz)
            zz,e=step(zz,dd)
            clock.append(e)
        mu=seen[zz]
        cyc=path[mu:]
        word=clock[mu:]
        if literal(word,dd)!=cyc:
            raise ValueError('literal cycle replay')
        result=dict(source_word=w,d=d,p=p,order=len(logs),r=r,i=i,j=j,sign=sign,
                    phase_i=xs[i],phase_j=xs[j],seed_bits=z.bit_length(),
                    gcd=g,reduced_forcing=dd,transient=mu,target_word=word,
                    native_target_min=g*min(cyc),native_target_max=g*max(cyc),
                    target_conductor=conductor(word),target_K=len(cyc),
                    source_K=len(w),source_M=max(xs),max_trajectory_bits=max(x.bit_length() for x in path))
        result['descent']=(len(cyc),g*max(cyc)) < (len(w),max(xs)) and not (len(cyc)==1 and g*cyc[0]==d)
        return result

    rows=[]
    for sign in [1,-1]:
        for candidate in sorted(c for c in candidates if c[0]<=10000 and c[3]==sign):
            result=test(candidate)
            rows.append(result)
            if result['descent']:
                break
    return rows
