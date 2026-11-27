"""Finite first test of the full band-mixture signed Fourier defect.

Every future side is kept: no replacement of short destination bands by their
free-horizon average. Float Fourier diagnostics are cross-checked against
direct actual positive orbit sums at the reported horizons.
"""
import json
from math import log2
from pathlib import Path
import sys

OUTPUT = Path(sys.argv[1])
OUTPUT.mkdir(parents=True, exist_ok=True)
import numpy as np

q=.25
z=3**q
kappa=(1+z)/2**(1+q)
p=z/(1+z)
images={}
for K in (9,12,16):
    ys=[]; os=[]
    for E in range(1<<K,1<<(K+1)):
        x,o=E,0
        for _ in range(K):
            o+=x&1
            x=(3*x+1)//2 if x&1 else x//2
        ys.append(x);os.append(o)
    ys=np.array(ys,dtype=np.uint64)
    w=np.power(z,np.array(os))/(1+z)**K
    js=np.array([int(x).bit_length()-1 for x in ys])
    images[K]=(ys,w,np.bincount(js,weights=w))

mu=np.ones(1,dtype=complex)
rows=[]
for s in range(1,21):
    N=1<<s
    k=np.arange(N,dtype=np.uint64)
    ki=(k*pow(3,-1,N))&(N-1)
    mu=(1-p)*mu[k&((N>>1)-1)]+p*np.exp(2j*np.pi*ki/N)*mu[ki&((N>>1)-1)]
    if s not in (4,8,12,16,20): continue
    for K,(ys,w,bands) in images.items():
        h=np.bincount((ys&(N-1)).astype(np.int64),weights=w,minlength=N)
        v=np.zeros(N)
        for J,mass in enumerate(bands):
            if J>=s: v+=mass/N
            else: v[(1<<J):(1<<(J+1))]+=mass/(1<<J)
        if not (abs(h.sum() - 1) < 1e-11 and abs(v.sum() - 1) < 1e-11):
            raise AssertionError('failed: abs(h.sum() - 1) < 1e-11 and abs(v.sum() - 1) < 1e-11')
        H=np.conj(np.fft.fft(h));V=np.conj(np.fft.fft(v))
        left=float(np.real(np.dot(mu,H)))
        right=float(np.real(np.dot(mu,V)))
        xx=ys.copy(); odd=np.zeros(len(ys),dtype=int)
        for _ in range(s):
            bit=xx&1
            odd+=bit.astype(int)
            xx=np.where(bit,(3*xx+1)//2,xx//2)
        direct=float(np.dot(w,np.power(z,odd))/((1+z)/2)**s)
        if not (abs(left - direct) < 1e-10):
            raise AssertionError('failed: abs(left - direct) < 1e-10')
        A=.9/kappa**K
        defect=H-A*V
        signed=float(np.real(np.dot(mu[1:],defect[1:])))
        abs_cost=float(np.dot(np.abs(mu[1:]),np.abs(defect[1:])))
        if not (abs(signed - (left - A * right - (1 - A))) < 1e-10):
            raise AssertionError('failed: abs(signed - (left - A * right - (1 - A))) < 1e-10')
        rows.append(dict(K=K,s=s,A=A,allowance=A-1,full_ff_coefficient=kappa**K*left/right,
                         signed_nonzero=signed,absolute_nonzero=abs_cost,
                         absolute_sufficient=abs_cost<=A-1))
        print(json.dumps(rows[-1]),flush=True)
(OUTPUT / 'signed_defect.json').write_text(json.dumps(rows,indent=2)+'\n')
