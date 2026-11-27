"""Finite first test of the complete-source size condition in cell (17,27).

Enumerate primitive binary sources in (K,A)=(17,27). Retain every complete
source satisfying all valley bounds T,H >= delta, and with a cyclic 11.
Try the exact old pulse language at the minimum source rotation; a failure
there is then tried at all rotations. This is not an ordinary-source proof.
"""
from itertools import combinations
from math import gcd
from .literal import N,D,F,root,rank,require
from .quotients import describe

def target(w,g,exact=False):
    k=len(w);base=N(w);dd=D(w);choices=[]
    cs=[[0,1] for _ in w];cs[0]=[1];choices.append(cs)
    for q in range(1,k-2):
        if w[q]!=2:continue
        cs=[[1] for _ in w];cs[q]=[2]
        for j in range(q+2,k):cs[j]=[0,1]
        choices.append(cs)
    checked=0
    for cs in choices:
        todo=[(1,1,0,0,False,())]
        while todo:
            i,h,nt,ss,nb,pre=todo.pop()
            if i==k:
                e=w[-1]+1-h
                if e<1:continue
                nn=3*nt+2**ss
                if (nb or e>=3) and nn<base:
                    checked+=1
                    if nn%g==0 and (not exact or gcd(nn,dd)==g):
                        t=pre+(e,)
                        require(N(t)==nn and sum(t)==sum(w) and rank(t)<rank(w),'literal admitted strict target')
                        return t,checked
                continue
            for hh in cs[i]:
                e=w[i-1]+hh-h
                if e<1:continue
                todo.append((i+1,hh,3*nt+2**ss,ss+e,nb or e>=3,pre+(e,)))
    return None,checked

def construct_cell():
    k,a=17,27;dd=2**a-3**k;rows=[];necks=0;sizepass=0
    for twos in combinations(range(k),a-k):
        w=[1]*k
        for j in twos:w[j]=2
        w=tuple(w)
        if len(root(w))!=k:continue
        n0=N(w);nn=n0;minimum=True
        for e in w:
            nn=(3*nn+dd)//2**e
            if nn<n0:minimum=False;break
        if not minimum:continue
        necks+=1
        if not any(w[i]==w[i-1]==1 for i in range(k)):continue
        desc=describe(w)
        if not desc['passes_size']:continue
        sizepass+=1;g=desc['G'];answer,checked=target(w,g);rot=0
        if answer is None:
            for rot in range(1,k):
                v=w[rot:]+w[:rot];answer,cnt=target(v,g);checked+=cnt
                if answer is not None:break
        exact_target=answer if answer and gcd(N(answer),dd)==g else None
        exact_rotation=rot;exact_checked=0
        if exact_target is None:
            for exact_rotation in range(k):
                z=w[exact_rotation:]+w[:exact_rotation]
                exact_target,cnt=target(z,g,exact=True);exact_checked+=cnt
                if exact_target is not None:break
        rows.append(dict(source=w,G=g,delta=desc['delta'],min_t=str(min(F(v['t']) for v in desc['valleys'])),min_h=str(min(F(v['h']) for v in desc['valleys'])),strong=desc['passes_strong_size'],target=answer,target_gcd=gcd(N(answer),dd) if answer else None,rotation=rot,checked=checked,exact_target=exact_target,exact_rotation=exact_rotation,exact_checked=exact_checked))
    known=tuple(map(int,'12111212221222122'));t,cnt=target(known,gcd(N(known),D(known)))
    require(t is not None,'retained positive first test')
    out=dict(cell=[k,a],primitive_necklaces=necks,size_pass_with_11=sizepass,rows=rows,retained=dict(source=known,target=t,checked=cnt))
    return out
