"""Exact minimum l1 heights on a specified diagonal of the window profile.

For each retained word length N>=2 set d=floor(3(N-1)/4), K=N-1.
Minimize ||b||_1 subject to c_(d+1)..c_(K-1)=0 and c_K>=1.
Sign symmetry makes c_K>=1 equivalent to c_K!=0 for this minimization.
The cutoff 127 keeps every found failure coefficient nonzero modulo 128.
UNSAT/SAT uses integer arithmetic. Timeout is reported as unknown.
"""
import json
import runpy
import sys
from pathlib import Path
import os
import z3

HERE=Path(__file__).resolve().parent
OUT = Path(os.environ["COMPARISON_OUTPUT"])
ASSETS = HERE.parent / "assets"
old=runpy.run_path(str(HERE/'native.py'))


def minimum(word):
    e=list(map(int,word))
    N=len(e)
    if N<2:
        return dict(N=N,standing='no window')
    K=N-1
    d=3*K//4
    rows=old['kernel_rows'](e,d,K)
    possible=[b for b in rows if old['conv'](b,e,K)!=0]
    if not possible:
        return dict(N=N,d=d,K=K,standing='no failing vector in full rational kernel')
    upper=min(sum(map(abs,b)) for b in possible)
    b=[z3.Int('b%d'%i) for i in range(d+1)]
    height=z3.Sum([z3.If(v>=0,v,-v) for v in b])
    sol=z3.Solver()
    sol.set(timeout=5000,threads=1)
    for k in range(d+1,K):
        sol.add(z3.Sum([e[k-j]*b[j] for j in range(d+1)])==0)
    sol.add(z3.Sum([e[K-j]*b[j] for j in range(d+1)])>=1)
    unknown=False
    for H in range(1,min(upper,127)+1):
        sol.push()
        sol.add(height<=H)
        verdict=sol.check()
        if verdict==z3.sat:
            model=sol.model()
            vec=[model.eval(v).as_long() for v in b]
            old['need'](sum(map(abs,vec))==H,'minimum height witnessed')
            old['need'](all(old['conv'](vec,e,k)==0 for k in range(d+1,K)),'window exact')
            old['need'](1<=old['conv'](vec,e,K)<=H<=127,'certified future failure')
            return dict(N=N,d=d,K=K,H=H,b=vec,standing='upper bound only' if unknown else 'exact minimum')
        if verdict==z3.unknown:
            unknown=True
            return dict(N=N,d=d,K=K,H_LLL=upper,H_unsolved=H,standing='solver timeout')
        sol.pop()
    return dict(N=N,d=d,K=K,H_LLL=upper,standing='no height<=127')


def main():
    data=json.loads(old['MINIMA'].read_text())
    out=[]
    for row in data:
        rec=minimum(row['delta_word'])
        out.append(rec)
        print({k:v for k,v in rec.items() if k!='b'},flush=True)
    m=14038596381612258492094717403681371
    n=old['odd_orbit'](m)[5]['n']
    y=115*((n+5)//36)-9
    word=''.join(map(str,old['legal_length'](y,100)))
    rec=minimum(word)
    rec['original']=m
    out.append(rec)
    (OUT/'height_profile.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
