"""Literal coefficient test for a polynomial repair of the Gaussian filter.

The variable t is formal, subsequently evaluated at 2/3.  Every equation is
an integer coefficient equation, stronger than its evaluated binary
congruence.  Full column rank modulo a prime certifies nonexistence over Q.
Peeling singleton equations is exact over Z, not a numerical heuristic.
"""
from collections import defaultdict, deque
from math import isqrt
from pathlib import Path
import json
import argparse
from flint import nmod_mat, fmpz_mat

from common import OUT as HERE


def system(r, kind='native', overhead=0, profile='cofactor'):
    m,n=3*r,2*r
    L=m+n+1
    E=m*(m+1)//2+m*n+18*L
    c=[];bb=0
    for i in range(L+n+2):
        if kind=='native': bb+=isqrt(i)
        c.append(i*(i-1)//2+bb)
    lo=[m*j for j in range(n+1)]
    hi=[j*(m+n-j) for j in range(n+1)]
    if profile=='cofactor':
        lo=[j*(c[m+1]-c[m]) for j in range(n+1)]
        hi=[sum(c[m+n+2-2*i]-c[m+n+1-2*i] for i in range(1,j+1)) for j in range(n+1)]
    vars=[(j,e) for j in range(n+1) for e in range(lo[j],hi[j]+overhead+1)]
    equations=defaultdict(set)
    for v,(j,e) in enumerate(vars):
        for k in range(m+1,L):
            s=e+c[k-j]
            if s<E-18*k:
                equations[k,s].add(v)
    equations=list(equations.values())
    incidence=[[] for _ in vars]
    for a,row in enumerate(equations):
        for v in row: incidence[v].append(a)
    queue=deque(i for i,row in enumerate(equations) if len(row)==1)
    dead=set()
    while queue:
        a=queue.popleft()
        if len(equations[a])!=1: continue
        v=next(iter(equations[a]))
        if v in dead: continue
        dead.add(v)
        for b in incidence[v]:
            equations[b].discard(v)
            if len(equations[b])==1: queue.append(b)
    alive=[v for v in range(len(vars)) if v not in dead]
    index={v:i for i,v in enumerate(alive)}
    core=list({tuple(sorted(index[v] for v in row)) for row in equations if row})
    rec=dict(r=r,kind=kind,profile=profile,overhead=overhead,variables=len(vars),
             peeled=len(dead),core_columns=len(alive),core_rows=len(core),
             m=m,n=n,E=E,lo=lo,hi=hi)
    return rec,vars,alive,core,c


def ranktest(r,kind='native',overhead=0,profile='cofactor',exact=False):
    rec,vars,alive,core,c=system(r,kind,overhead,profile)
    k=len(alive)
    if k:
        matrix=[[int(j in row) for j in range(k)] for row in map(set,core)]
        M=nmod_mat(matrix,1000000007)
        rank=M.rank()
        rec['modular_nullity']=k-rank
        if exact and k<=3500:
            Z=fmpz_mat(matrix)
            if not matrix: Z=fmpz_mat(0,k)
            X,nullity=Z.nullspace()
            if Z*X!=fmpz_mat(Z.nrows(),X.ncols()):
                raise AssertionError('exact integer nullspace membership')
            rec['exact_nullity']=nullity
            rec['vectors']=[[(vars[v][0],vars[v][1],str(X[i,j])) for i,v in enumerate(alive) if X[i,j]] for j in range(nullity)]
    else:
        rec['modular_nullity']=0
        rec['exact_nullity']=0
    return rec


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--orders',default='1,2,3,4,6,8')
    p.add_argument('--overhead',type=int,default=0)
    p.add_argument('--profile',default='cofactor')
    p.add_argument('--exact',action='store_true')
    p.add_argument('--native-only',action='store_true')
    a=p.parse_args()
    records=[]
    for r in map(int,a.orders.split(',')):
        for kind in (['native'] if a.native_only else ['affine','native']):
            rec=ranktest(r,kind,a.overhead,a.profile,a.exact)
            print({k:v for k,v in rec.items() if k not in ('vectors','lo','hi')},flush=True)
            records.append(rec)
            (HERE/f'q_polynomial_{a.profile}_{a.overhead}.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':main()
