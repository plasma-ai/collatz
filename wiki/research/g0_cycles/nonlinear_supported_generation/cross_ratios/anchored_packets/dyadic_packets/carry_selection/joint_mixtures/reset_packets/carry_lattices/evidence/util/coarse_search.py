"""First test: fixed-source positive three-step packets 121 and 131.

Floating linear programming proposes supports only. Every returned positive
witness is reconstructed over Fraction and checked in the full exact system.
Lack of a proposed support is not retained as an exact infeasibility proof.
"""
from itertools import combinations
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
import arithmetic as a


def exact_rect(M,b):
    q=len(M[0]);A=[[F(t) for t in row]+[F(v)] for row,v in zip(M,b)]
    r=0;piv=[]
    for j in range(q):
        p=next((i for i in range(r,len(A)) if A[i][j]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r];v=A[r][j];A[r]=[t/v for t in A[r]]
        for i in range(len(A)):
            if i!=r:
                v=A[i][j]
                if v:A[i]=[x-v*y for x,y in zip(A[i],A[r])]
        piv.append(j);r+=1
    if any(all(t==0 for t in row[:q]) and row[-1] for row in A):return None
    if r!=q:return None
    out=[F(0)]*q
    for i,j in enumerate(piv):out[j]=A[i][-1]
    a.need(all(sum(x*y for x,y in zip(row,out))==v for row,v in zip(M,b)),'rectangular reconstruction')
    return out


def test(w):
    n=len(w);A=sum(w);r=n//3
    a.need(n%3==0,'three-step partition')
    twos=5*r-A
    counts=dict(targets=0,raw_peak=0,composed_peak=0,numerical_positive=0,exact_positive=0)
    xs=a.orbit(w)
    if not 0<=twos<=r:return dict(w=w,outside_clock=True)
    rows=[[1]*n]
    for j in range(1,r):rows.append([2**a.clock_sum(w,p,3*j) for p in range(n)])
    for j in range(r):rows.append([2**a.clock_sum(w,p,3*j)*a.carry(a.block(w,p,3*j,3*j+3)) for p in range(n)])
    proposal=np.array(rows,dtype=float)
    scales=np.max(np.abs(proposal),axis=1)
    proposal=proposal/scales[:,None]
    # alpha_i=beta_i+t, beta_i>=0. Maximize strict common lower bound t.
    proposal=np.column_stack((proposal,proposal.sum(axis=1)))
    objective=np.zeros(n+1);objective[-1]=-1
    successes=[]
    for expand in combinations(range(r),twos):
        v=tuple(e for j in range(r) for e in ((1,2,1) if j in expand else (1,3,1)))
        counts['targets']+=1
        ys=a.orbit(v)
        if max(ys)<max(xs):counts['raw_peak']+=1
        retuned=tuple(e for j in range(r) for e in ((1,1,2) if j in expand else (1,2,2)))
        zs=a.orbit(retuned)
        if max(zs)>=max(xs):continue
        counts['composed_peak']+=1
        rhs=[1]+[2**sum(v[:3*j]) for j in range(1,r)]+[2**sum(v[:3*j])*a.carry(v[3*j:3*j+3]) for j in range(r)]
        res=linprog(objective,A_eq=proposal,b_eq=np.array(rhs,dtype=float)/scales,bounds=(0,None),method='highs',options={'threads':1})
        if not res.success or res.x[-1]<=1e-9:continue
        counts['numerical_positive']+=1
        support=[i for i in range(n) if res.x[i]>1e-8]
        small=[[row[i] for i in support]+[sum(row)] for row in rows]
        exact=exact_rect(small,rhs)
        if exact is None or min(exact)<0 or exact[-1]<=0:continue
        al=[exact[-1]]*n
        for i,t in zip(support,exact[:-1]):al[i]+=t
        a.need(min(al)>0 and all(sum(x*y for x,y in zip(row,al))==v for row,v in zip(rows,rhs)),'all exact coarse constraints')
        a.need(sum(t*x for t,x in zip(al,xs))==ys[0],'exact scalar closed anchor')
        Q=lcm(*(t.denominator for t in al))
        counts['exact_positive']+=1
        successes.append(dict(v=v,retuned=retuned,alpha=al,Q=Q,gcd_Q_D=gcd(Q,a.disc(w)),source_class=a.cls(w),target_class=a.cls(v),source_max=max(xs),target_max=max(ys),retuned_max=max(zs)))
        if gcd(Q,a.disc(w))==1:break
    return dict(w=w,counts=counts,successes=successes,
                qualification='Numerical non-discovery is not exact infeasibility.')


def main():
    E=tuple(map(int,'12211121122'));Fword=tuple(map(int,'1222'))
    result=[test(Fword*3+E+Fword*2+E),test(tuple(map(int,'12122'))*3)]
    a.write_json("coarse_search", result)
    print(json.dumps(result,default=str))


if __name__=='__main__':main()
