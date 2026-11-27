"""Exploratory spatial Hardy projection of the explicit time outer factor.

Predicted test: cycle controls retain normalization and bounded leakage;
a growing prefix may lose normalization or increase leakage. Finite success
is not a uniform estimate. Grids are diagnostic, not certified enclosures.
"""
import argparse
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key] = '1'
from pathlib import Path
import json
import math
import numpy as np


def trajectory(n,N,a=3,c=1):
    xs=[]
    for t in range(N):
        xs.append(n)
        n=(a*n+c)//2 if n%2 else n//2
    return xs


def projector(values):
    size=values.shape[1]
    cs=np.fft.fft(values,axis=1)
    cs[:,size//2:]=0
    return np.fft.ifft(cs,axis=1)


def run(xs, T=512, double_u=False):
    N=len(xs)
    U=1 << max(7,(8*(max(xs)+1)-1).bit_length())
    if double_u:
        U*=2
    if U*T > 12_000_000:
        return {'skipped':'grid limit','N':N,'max_exponent':max(xs),'T':T,'U':U}
    phi=2*np.pi*np.arange(U)/U
    F=np.zeros((T,U),dtype=np.complex128)
    for t,x in enumerate(xs):
        F[t]=np.exp(1j*x*phi)
    F=np.fft.ifft(F,axis=0)*T
    logw=np.log1p(abs(F)**2)
    m=logw.mean(axis=0)
    normalization=float(np.exp(-m/2).mean())
    mass=float(m.mean())
    coefficients=np.fft.fft(logw,axis=0)/T
    del logw,m
    coefficients[1:T//2]*=2
    coefficients[T//2+1:]=0
    b=np.exp(-0.5*np.fft.ifft(coefficients,axis=0)*T)
    del coefficients
    h=projector(b)
    gplus=projector(b*F)
    product=h*F
    leakage=float(np.mean(abs(gplus-product)**2))
    raw_energy=float(np.mean(abs(h)**2)+np.mean(abs(product)**2))
    h_norm=float(np.mean(abs(h)**2))
    g_norm=float(np.mean(abs(gplus)**2))
    constant=complex(h.mean())
    out={'N':N,'T':T,'U':U,'max_exponent':max(xs),'M':mass,
         'c':normalization,'constant_sampling_error':abs(constant-normalization),
         'h_norm_sq':h_norm,'g_projection_norm_sq':g_norm,
         'commutator_norm_sq':leakage,'normalized_energy':raw_energy/(normalization**2),
         'certificate_upper':(1+(1+math.sqrt(leakage))**2)/(normalization**2)}
    del F,b,h,gplus,product
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--outdir", type=Path, help="optional disposable output directory")
    parser.add_argument("--quick", action="store_true", help="only the source-3 N=16 diagnostic")
    args = parser.parse_args()
    rows=[]
    cases=[(3,1,3,[8,16,32,64,128]),(3,1,21,[8,16,32,64]),
           (3,1,27,[8,16,24,32]),(3,-1,5,[8,16,32,64]),
           (5,1,7,[8,12,16])]
    cases += [(3,1,(4**j-1)//3,[2*j+8]) for j in range(2,6)]
    if args.quick:
        cases = [(3,1,3,[16])]
    for a,c,n,ns in cases:
        for N in ns:
            row=run(trajectory(n,N,a,c))
            row.update({'a':a,'offset':c,'source':n})
            rows.append(row)
            print(json.dumps(row),flush=True)
    convergence=[]
    for n,N in ([] if args.quick else [(3,16),(27,16)]):
        for T,du in [(512,False),(1024,True)]:
            row=run(trajectory(n,N),T,du)
            row.update({'source':n})
            convergence.append(row)
            print(json.dumps({'convergence':row}),flush=True)
    if args.outdir is not None:
        args.outdir.mkdir(parents=True, exist_ok=True)
        output = args.outdir/"outer_diagnostics.json"
        output.write_text(json.dumps(
            {'exploratory':True,'cases':rows,'convergence':convergence},indent=2)+'\n')

if __name__=='__main__':
    main()
