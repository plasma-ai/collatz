"""Primitive Fourier coefficients of the biased first-parity law.

Tests the proposed uniform primitive-frequency exponential contraction;
diagnostic floats only. The recurrence is checked against direct enumeration.
"""
import json
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)
import numpy as np

rows=[]
for q in (.25,.49):
    z=3**q
    p=z/(1+z)
    mu=np.ones(1,dtype=complex)
    for t in range(1,23):
        N=1<<t
        k=np.arange(N,dtype=np.uint64)
        ki=(k*pow(3,-1,N))&(N-1)
        mu=(1-p)*mu[k&((N>>1)-1)]+p*np.exp(2j*np.pi*ki/N)*mu[ki&((N>>1)-1)]
        if t<=10:
            direct=np.zeros(N)
            for x in range(N):
                y,o=x,0
                for _ in range(t):
                    o+=y&1
                    y=(3*y+1)//2 if y&1 else y//2
                direct[x]=z**o/(1+z)**t
            # For the negative Fourier convention the odd inverse contributes
            # exp(+2*pi*i*k*3^(-1)/2^t).
            if not (np.max(np.abs(mu - np.fft.fft(direct))) < 1e-12):
                raise AssertionError('failed: np.max(np.abs(mu - np.fft.fft(direct))) < 1e-12')
        a=np.abs(mu[1::2])
        idx=2*int(a.argmax())+1
        rows.append(dict(q=q,t=t,primitive_max=float(a.max()),at=idx,
                         rms=float(np.sqrt(np.mean(a*a)))))
        print(json.dumps(rows[-1]),flush=True)
(OUTPUT / 'fourier_probe.json').write_text(json.dumps(rows,indent=2)+'\n')
