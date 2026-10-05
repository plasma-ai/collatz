#!/usr/bin/env python3
"""Exact exhaustive rep-clock census for all 2^j codes, j<=14.

Checks raw and normalized least positive cylinder residues and the sign-flipped
twin minimum against assets/rep_clock_results.json.  Exact integer arithmetic;
expected runtime below one second.
"""
from pathlib import Path
import json
J=14
P3=[1]
for _ in range(3*J+1): P3.append(P3[-1]*3)
seg={}
for d in (2,3):
    s=d+1; c=P3[d]-(1<<d); mod=1<<s
    seg[d]=(s,c,(-c*pow(P3[d],-1,mod))%mod)
inv={(D,d):pow(P3[D],-1,1<<(d+1)) for D in range(3*J+1) for d in (2,3)}
raw=[None]*(J+1)       # (R,D,N,code)
norm=[None]*(J+1)      # (R,D,N,code), minimizing log2(R)/N exactly
twin=[None]*(J+1)
nodes=0

def dfs(dep,R,y,D,N,code,carry):
    global nodes
    if dep==J:return
    for bit,d in ((0,2),(1,3)):
        s,seg_c,r0=seg[d]
        lift=((r0-y)*inv[(D,d)])&((1<<s)-1)
        R2=R+(lift<<N)
        y2=(P3[d]*(y+lift*P3[D])+seg_c)>>s
        D2,N2=D+d,N+s; dep2=dep+1; code2=(code<<1)|bit
        carry2=P3[d]*carry+(1<<N)*seg_c
        assert P3[D2]*R2+carry2 == y2*(1<<N2)
        rec=(R2,D2,N2,code2)
        if raw[dep2] is None or R2<raw[dep2][0]: raw[dep2]=rec
        if norm[dep2] is None:
            norm[dep2]=rec
        else:
            bR,bD,bN,bcode=norm[dep2]
            # log(R2)/N2 < log(bR)/bN iff R2^bN < bR^N2.
            if pow(R2,bN)<pow(bR,N2): norm[dep2]=rec
        Rt=(1<<N2)-R2
        trec=(Rt,D2,N2,code2)
        if twin[dep2] is None or Rt<twin[dep2][0]: twin[dep2]=trec
        nodes+=1
        dfs(dep2,R2,y2,D2,N2,code2,carry2)

dfs(0,0,0,0,0,0,0)
ref=json.loads((Path(__file__).resolve().parent.parent/'assets/rep_clock_results.json').read_text())
assert ref['scope']=={'exact':True,'max_j':14}
for j,row in enumerate(ref['rows'],1):
    R,D,N,code=raw[j]
    assert (R,D,N,f'{code:0{j}b}')==(row['m'],row['m_D'],row['m_N'],row['m_code'])
    Rn,Dn,Nn,coden=norm[j]
    assert (Rn,Nn,f'{coden:0{j}b}')==(row['min_normalized_rep'],row['min_normalized_N'],row['min_normalized_code'])
    Rt,Dt,Nt,codet=twin[j]
    assert Rt==row['twin_min']==5
    assert f'{codet:0{j}b}'==row['twin_min_code']=='0'*j
    assert (1<<Nt)-raw[j][0] >= 5  # independent lower bound from exhaustive min
print(f'PASS exact rep-clock asset reproduced: nodes={nodes}, depths=1..{J}')
print(f'PASS j=14 raw minimum={raw[14][0]} code={raw[14][3]:014b}')
print('PASS normalized minima fluctuate; no exponent-to-one assertion is tested')
print('PASS twin minimum = 5 at every depth, attained by the all-zero code')
print('ALL CHECKS PASS')
