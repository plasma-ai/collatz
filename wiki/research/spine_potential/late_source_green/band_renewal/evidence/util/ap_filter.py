"""First test of absolute Fourier control with the exact AP filter.

All Fourier and trigonometric values here are diagnostic floats. The identity
and the triangle-inequality bound are derived in the spectral comparison page. No cancellation
between prefix offsets or between Fourier modes is assumed.
"""
import json
from math import comb
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)
import numpy as np

q=.25
z=3**q
p=z/(1+z)
kappa=(1+z)/(2**(1+q))
mu=np.ones(1,dtype=complex)
rows=[]
for n in range(1,21):
    N=1<<n
    k=np.arange(N,dtype=np.uint64)
    ki=(k*pow(3,-1,N))&(N-1)
    mu=(1-p)*mu[k&((N>>1)-1)]+p*np.exp(2j*np.pi*ki/N)*mu[ki&((N>>1)-1)]
    for m in (8,12):
        s=n-m
        if s not in (1,2,4,8): continue
        ks=k[1:]
        mags=np.abs(mu[1:])
        for L in (4,8,12):
            K=L+m
            b=0.
            worst=0.
            for o in range(L+1):
                r=(ks*pow(3,o,N))&(N-1)
                D=np.abs(np.sin(np.pi*(r%(1<<s))/(1<<s)))/((1<<m)*np.sin(np.pi*r/N))
                D[r%(1<<s)==0]=0.
                v=float(np.dot(mags,D))
                b+=comb(L,o)*p**o*(1-p)**(L-o)*v
                worst=max(worst,v)
            h=0
            while 3**h < 1<<s: h+=1
            eps=sum(comb(K,o)*p**o*(1-p)**(K-o) for o in range(h))
            rows.append(dict(K=K,L=L,m=m,s=s,error_bound=b,worst_prefix_count_bound=worst,
                             sufficient_ff_coefficient=kappa**K*(1+b)/(1-eps)))
            print(json.dumps(rows[-1]),flush=True)
(OUTPUT / 'ap_filter.json').write_text(json.dumps(rows,indent=2)+'\n')
