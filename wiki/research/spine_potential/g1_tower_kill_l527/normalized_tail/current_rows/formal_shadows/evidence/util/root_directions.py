"""Full-source sign/actual-root candidates and exact paid repetition tests."""
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path
import json
import sys

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
UTIL=ROOT/'wiki/theory/g1_tower/L3356_short_contact_primitive_witness/evidence/util'
sys.path.insert(0,str(UTIL))
import kernel as k
from words import critical_entropic
from flint import fmpq_mat

OUT=Path(__file__).resolve().parents[1]/'output/directions.jsonl'

def require(ok,msg):
    if not ok: raise RuntimeError(msg)

def emit(out):
    with OUT.open('a') as f: f.write(json.dumps(out)+'\n')
    print(json.dumps(out),flush=True)

def candidates(label,word,n,N,Y,a=3,eta=1,actual=False):
    f,J,_=k.c.source_data(word,N+1,eta)
    z=k.snapshot(f,J,n,N,list(range(n+1)),a,Y)
    if z['image_rank']!=2:
        emit(dict(label=label,n=n,N=N,rank=z['image_rank']))
        return
    form=k.mat_list(z['Q'])
    b,_=k.c.Q.gauss([[z['a2'],z['b2']],[0,z['c2']]],form)
    root_support=None
    if z['kernel']==2:
        rootlift=fmpq_mat([[1,-Y]])*z['Q']*z['R'].transpose()*fmpq_mat(z['K'])
        require(rootlift*fmpq_mat(z['T'])==fmpq_mat([[1,-Y]]), 'exact root lift')
        root_support=sum(bool(v) for v in rootlift.entries())
    weights=[2**(n-m)*a**m for m in range(n+1)]
    bests={};first=None
    rho=k.c.Q.bank_residue(word,min(len(word),z['M']+50),a,eta)
    for i,j in [(i,j) for i in range(-3,4) for j in range(-3,4) if gcd(i,j)==1]:
        w=[i*b[0][t]+j*b[1][t] for t in range(2)]
        if w[0]<0 or (w[0]==0 and w[1]<0): w=[-t for t in w]
        lift=fmpq_mat([w])*z['Q']*z['R'].transpose()*fmpq_mat(z['K'])
        require(lift*fmpq_mat(z['T'])==fmpq_mat([w]),'full source lift')
        D=sum(abs(k.c.Q.fq(lift[0,t]))*weights[t] for t in range(n+1))
        value=w[0]*Y+w[1]
        require(abs(value)<=D*z['price'],'full original-bank price')
        require((w[0]*rho+w[1])%2**z['M']==0,'complete source congruence')
        if actual:
            require(value%2**z['M']==0,'actual bank congruence')
            if value:
                require(D*z['price']>=2**z['M'],'actual root-safe ceiling')
        margin=z['M']-k.c.bitlog(D)-k.c.bitlog(z['price'])
        eligible={'nonzero_at_bank':value!=0,
                  'nonpositive_root':w[0]*w[1]>=0,
                  'prime_guard':w[0]%a==0 and w[1]%a!=0}
        row=dict(coefficients=[i,j],margin=margin,root=str(F(-w[1],w[0])) if w[0] else None,
                 zero_at_bank=value==0,guard=eligible['prime_guard'])
        if (i,j)==(1,0): first=row
        for key,yes in eligible.items():
            if yes and (key not in bests or margin>bests[key]['margin']): bests[key]=row
    # roots can be hundreds of digits; retain exact roots on disk, print concise rows.
    out=dict(label=label,n=n,N=N,a=a,eta=eta,M=z['M'],root_support=root_support,first=first,bests=bests)
    with OUT.open('a') as file: file.write(json.dumps(out)+'\n')
    print(json.dumps(dict(label=label,n=n,N=N,a=a,eta=eta,M=z['M'],root_support=root_support,
          first_safe=first and not first['zero_at_bank'],
          first_root_sign=(0 if not first or first['root'] is None else
                           (1 if F(first['root'])>0 else -1)),
          margins={q:r['margin'] for q,r in bests.items()})),flush=True)


    return out
