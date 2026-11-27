"""Exact-index Fourier recurrence along frequencies +/-3^r.

Complex arithmetic is diagnostic; integer frequencies and all lifts are exact.
This is not an orbit census and proves no Fourier estimate.
"""
import cmath
import json
import math
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)

N=512
R=math.ceil(N/math.log2(3))
rows=[]
for q in (.25,.49):
    p=3**q/(1+3**q)
    lo=-N
    prev=[1+0j]*(R-lo+1)
    for t in range(1,N+1):
        newlo=lo+1
        mod=1<<t
        f=pow(3,newlo-1,mod)
        cur=[]
        for j,r in enumerate(range(newlo,R+1)):
            # prev[j] is r-1 and prev[j+1] is r.
            cur.append((1-p)*prev[j+1]+p*cmath.exp(2j*math.pi*(f/mod))*prev[j])
            f=(3*f)%mod
        prev,lo=cur,newlo
        if t in (16,22,32,64,128,256,512):
            allowed=min(R,math.floor((t-1)/math.log2(3)))
            r=max(range(allowed+1),key=lambda r:abs(prev[r-lo]))
            val=prev[r-lo]
            rows.append(dict(q=q,t=t,r=r,amplitude=abs(val),times_t=t*abs(val),
                             real=val.real,imag=val.imag))
            print(json.dumps(rows[-1]),flush=True)
(OUTPUT / 'resonance.json').write_text(json.dumps(rows,indent=2)+'\n')
