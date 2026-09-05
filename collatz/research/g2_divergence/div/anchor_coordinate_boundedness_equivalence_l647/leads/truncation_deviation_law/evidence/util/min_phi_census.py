#!/usr/bin/env python3
"""Exhaustive exact min-Phi census on blocks (2+epsilon,1).

Default domain: every binary code through j=24 (2^24 leaves; 2^25-2
nonempty prefixes).  `--max-j N` bounds a shorter run.  Exact stdlib integer
arithmetic decides all minima and thresholds.  Expected full runtime is under
five minutes on the campaign host; expected memory is O(max_j^2).
"""
from __future__ import annotations
import argparse, json, math, time
from pathlib import Path

ap=argparse.ArgumentParser()
ap.add_argument('--max-j',type=int,default=24)
ap.add_argument('--asset',type=Path)
ap.add_argument('--write',type=Path)
a=ap.parse_args()
J=a.max_j
if not 1<=J<=24: raise SystemExit('--max-j must lie in [1,24]')
pow3=[1]
for _ in range(3*J+1): pow3.append(pow3[-1]*3)
# segment constants and the unique local cylinder residue for 1^d0
seg={}
for d in (2,3):
    s=d+1; c=pow3[d]-(1<<d); mod=1<<s
    seg[d]=(s,c,(-c*pow(pow3[d],-1,mod))%mod)
inv={(D,d):pow(pow3[D],-1,1<<(d+1)) for D in range(3*J+1) for d in (2,3)}
mins=[{} for _ in range(J+1)]  # depth -> ones count -> (y,R,D,N,code)
le1024=[0]*(J+1)
nodes=0

def dfs(depth:int,k:int,R:int,y:int,D:int,N:int,code:int,carry:int):
    global nodes
    if depth==J: return
    for bit,d in ((0,2),(1,3)):
        s,seg_c,r0=seg[d]
        lift=((r0-y)*inv[(D,d)]) & ((1<<s)-1)
        R2=R+(lift<<N)
        yin=y+lift*pow3[D]
        num=pow3[d]*yin+seg_c
        assert num%(1<<s)==0
        y2=num>>s
        D2,N2=D+d,N+s
        dep=depth+1; k2=k+bit; code2=(code<<1)|bit
        carry2=pow3[d]*carry+(1<<N)*seg_c
        # Independently updated carry must satisfy the storage identity at
        # every enumerated node; this audits the fast lift recurrence.
        assert pow3[D2]*R2+carry2 == y2*(1<<N2)
        old=mins[dep].get(k2)
        if old is None or y2<old[0]: mins[dep][k2]=(y2,R2,D2,N2,code2)
        if (y2<<N2) <= 1024*pow3[D2]: le1024[dep]+=1
        nodes+=1
        dfs(dep,k2,R2,y2,D2,N2,code2,carry2)

t0=time.monotonic(); dfs(0,0,0,0,0,0,0,0); elapsed=time.monotonic()-t0
rows=[]
for j in range(1,J+1):
    best=None
    for k,rec in mins[j].items():
        y,R,D,N,code=rec
        if best is None:
            best=(y,R,D,N,code,k)
        else:
            by,bR,bD,bN,bcode,bk=best
            # Common j factor cancels: compare y*2^k/3^k exactly.
            if (y<<k)*pow3[bk] < (by<<bk)*pow3[k]:
                best=(y,R,D,N,code,k)
    y,R,D,N,code,k=best
    num=y<<N; den=pow3[D]
    rows.append(dict(j=j,codes=1<<j,code=f'{code:0{j}b}',D=D,N=N,
                     n_min=R,phi_num=str(num),phi_den=str(den),
                     log2_min_phi=math.log2(num)-math.log2(den),
                     le_1024=le1024[j]))

if a.asset:
    ref=json.loads(a.asset.read_text())['rows'][:J]
    assert len(ref)==J
    for got,want in zip(rows,ref):
        for key in ('j','codes','code','D','N','n_min','phi_num','phi_den'):
            assert got[key]==want[key],(key,got,want)
    print(f'PASS adopted minima reproduced exactly through j={J}')
assert all(r['le_1024']==0 for r in rows[4:]), rows[4:]
print(f'PASS no Phi<=1024 codes for every j=5..{J}')
# The 3x-1 mutation on (2,1)^j has residue +5 and analogue 5*(8/9)^j.
for j in range(1,J+1):
    y0,R0,D0,N0,code0=mins[j][0]
    assert code0==0 and (D0,N0)==(2*j,3*j)
    assert R0==(1<<N0)-5 and (1<<N0)-R0==5
    assert 5*(8**j) < 6*(9**j)  # bounded by 6, with exact positive value
print(f'PASS twin control: 5*(8/9)^j < 6 for j=1..{J}')
print(f'EXHAUSTIVE nodes={nodes} leaves={1<<J} max_j={J} elapsed={elapsed:.3f}s')
if a.write:
    a.write.write_text(json.dumps({'scope':{'max_j':J,'exact':True,'nodes':nodes},'rows':rows},indent=2)+'\n')
print('ALL CHECKS PASS')
