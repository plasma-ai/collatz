"""Exact all-subset source-path optimization with an integer cost ledger.

Unit/chart toll columns have distinct binary clocks and q phases, and their
coefficients are prime to 2q. Every ordered partition of the fixed tolls is
allowed. The finite optimum does not address signed extra columns or H1.
"""
from support import pc, require
import argparse
import json
import math
import os
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz

sys.set_int_max_str_digits(0)
from norm_lifts import norm, outside
from subset_consumer import norm_ratio


def optimize(name, rows, q=3, sign=1):
    start=time.monotonic();n=len(rows);size=1<<n;full=size-1
    u=int(rows[0]['u']);v=int(rows[-1]['v']);P=sum(r['D'] for r in rows)
    K=0;p=P;ts=[];bs=[];ps=[]
    for r in rows:
        C=int(r['C']);require(math.gcd(C,2*q)==1, 'math.gcd(C,2*q)==1')
        require(q**r['D']*int(r['u'])+sign*C==int(r['v'])<<r['k'], "q**r['D']*int(r['u'])+sign*C==int(r['v'])<<r['k']")
        if q==5:
            require((int(r['u'])<<r['depth'])%3==1 and (int(r['v'])<<r['next_depth'])%3==1, "(int(r['u'])<<r['depth'])%3==1 and (int(r['v'])<<r['next_depth'])%3==1")
        p-=r['D'];ps.append(p);bs.append(K)
        ts.append(sign*C*(1<<K)*q**p);K+=r['k']
    source=q**P*u;z=v<<K
    require(source+sum(ts)==z and v%q, 'source+sum(ts)==z and v%q')
    old=norm([source]+ts+[-z],q);direct=norm([source,sum(ts),-z],q)
    U0=outside(u,q);nu=0;t=u
    while t%q==0:
        t//=q;nu+=1
    signed_source=fmpz(source);ts=list(map(fmpz,ts));qpowers=[fmpz(q)**x for x in ps]
    sums=[fmpz(0)]*size;groups=[fmpz(0)]*size;states=[fmpz(0)]*size
    state_bs=[0]*size;state_ps=[P+nu]*size;states[0]=fmpz(U0)
    for mask in range(1,size):
        bit=mask&-mask;j=bit.bit_length()-1
        sums[mask]=sums[mask^bit]+ts[j]
        last=mask.bit_length()-1
        groups[mask]=(abs(sums[mask])>>bs[j])//qpowers[last]
        missing=full^mask
        b=bs[(missing&-missing).bit_length()-1] if missing else K
        state_bs[mask]=b;state_ps[mask]=ps[last]
        s=signed_source+sums[mask];require(s>0, 's>0')
        states[mask]=(s>>b)//qpowers[last]
        require(groups[mask]>0 and groups[mask]%2 and groups[mask]%q, 'groups[mask]>0 and groups[mask]%2 and groups[mask]%q')
        require(states[mask]>0 and states[mask]%2 and states[mask]%q, 'states[mask]>0 and states[mask]%2 and states[mask]%q')
        require(s==(states[mask]<<b)*qpowers[last], 's==(states[mask]<<b)*qpowers[last]')
    costs=[fmpz(1)]*size;heights=[fmpz(1)]*size;parents=[0]*size
    compared=0;rejected=0;improved_states=0
    for mask in range(1,size):
        g=states[0].gcd(groups[mask])
        edge_state=states[0] if sign==1 else states[mask]
        costs[mask]=(edge_state//g)*(groups[mask]//g)
        heights[mask]=((states[mask]//g)<<state_bs[mask]) if sign==1 else \
            (fmpz(q)**(state_ps[0]-state_ps[mask]))*(states[0]//g)
        direct_cost=costs[mask]
        a=(mask-1)&mask
        while a:
            block=mask^a;g=states[a].gcd(groups[block])
            edge_state=states[a] if sign==1 else states[mask]
            left=edge_state//g;right=groups[block]//g
            lower=(costs[a].bit_length()-1)+(left.bit_length()-1)+(right.bit_length()-1)
            if lower>=costs[mask].bit_length():
                rejected+=1;a=(a-1)&mask;continue
            candidate=costs[a]*left*right;compared+=1
            if candidate<=costs[mask]:
                H=((states[mask]//g)<<(state_bs[mask]-state_bs[a])) if sign==1 else \
                    (fmpz(q)**(state_ps[a]-state_ps[mask]))*(states[a]//g)
                hp=heights[a]*H
                if candidate<costs[mask] or hp<heights[mask]:
                    costs[mask]=candidate;heights[mask]=hp;parents[mask]=a
            a=(a-1)&mask
        if costs[mask]<direct_cost:
            improved_states+=1
        if mask%2048==0:
            print(name,'states',mask,'of',size,'sec',round(time.monotonic()-start,2),flush=True)
    path=[];s=full
    while s:
        a=parents[s];path.append((a,s,s^a));s=a
    path.reverse()
    require(compared+rejected==3**n-2**(n+1)+1, 'compared+rejected==3**n-2**(n+1)+1')
    exact=F(1);hproduct=1;triangles=[]
    for a,b,block in path:
        left=source+int(sums[a]);right=int(sums[block]);end=source+int(sums[b])
        exact*=norm_ratio([left,right,-end],q)
        tri=norm([left,right,-end],q);triangles.append(tri)
        prim=list(map(int,tri['coordinates']));hproduct*=max(map(abs,prim))
    numerator=(1<<K) if sign==1 else q**(P+nu)
    require(exact==F(numerator,int(costs[full])), 'exact==F(numerator,int(costs[full]))')
    require(hproduct==int(heights[full]), 'hproduct==int(heights[full])')
    phi=math.log2(numerator)-math.log2(int(costs[full]))
    result=dict(name=name,q=q,sign=sign,n=n,K=K,P=P,source=str(u),endpoint=str(v),
        old=old,direct=direct,optimal_cost=str(costs[full]),height_product=str(heights[full]),
        Phi_sum=phi,S=math.log2(int(heights[full])),D=old['Phi']-phi,
        blocks=[[j for j in range(n) if block>>j&1] for _,_,block in path],triangles=triangles,
        states=size,improved_states=improved_states,exact_comparisons=compared,
        exact_rejections=rejected,seconds=time.monotonic()-start)
    print('ALL PATHS',name,'n',n,'sec',round(result['seconds'],2),'Phi',phi,
          'direct',direct['Phi'],'blocks',result['blocks'],'S',result['S'],flush=True)
    return result
