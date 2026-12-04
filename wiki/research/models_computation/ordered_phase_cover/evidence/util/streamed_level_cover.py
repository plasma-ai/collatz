"""Stream complete conductor coefficients; branch only as far as needed.

The complete common-J polynomial is retained algebraically. Coefficients and
cyclic words are generated on demand, avoiding a quadratic-size dense matrix.
"""
import json
import math
import time
from pathlib import Path

from .band_language import req
from .common_level_cover import run as materialized

HERE = Path(__file__).resolve().parent.parent / 'output'


def run(r,A,policy='both',node_cap=1000000):
    started=time.monotonic()
    t=A-r
    req(r < 2*t < 2*r and math.gcd(r,A) == 1,'positive binary mechanical slope above 3/2')
    D=(1 << A)-3**r
    req(D > 0,'positive original unit conductor')
    T=3**(r-1)
    C=U=0
    P=0
    # Complete numerator and complete unresolved mass, not a prefix estimate.
    for j in range(r):
        C += T
        if j and 0 < j*A % r < t:
            req(T % 2 == 0,'integer common lift coefficient')
            U += T//2
        if j+1 < r:
            nxt=(j+1)*A//r
            req(T % 3 == 0,'exact streamed native power')
            T=(T//3) << (nxt-P)
            P=nxt
    prep=time.monotonic()-started
    n=t-1

    def data(ell):
        j=-(-(ell*r)//t)
        p=j+ell-1
        q=r-1-j
        return j,p,q

    # Every depth uses the same two ends. No unused long coefficient list.
    frames=[(1,n,U)]
    inverses={}
    orders=[]
    coefficients=[]
    def extend(depth):
        while len(orders) <= depth:
            ell,rr,tail=frames[-1]
            pick=ell if policy == 'left' or (policy == 'both' and len(orders) % 2 == 0) else rr
            j,p,q=data(pick)
            co=(1 << p)*3**q
            orders.append(pick)
            coefficients.append(co)
            frames.append((ell+1,rr,tail-co) if pick == ell else (ell,rr-1,tail-co))

    def complete(h,S,depth,values):
        lo,hi,_=frames[depth]
        target=C-D*h-S
        selected=[data(i)[0] for i,v in zip(orders[:depth],values) if v]
        if lo <= hi:
            j,p,q=data(hi)
            div=3**q
            co=div << p
            for ell in range(hi,lo-1,-1):
                if target % div:
                    return None,'missing_native_radix_digit'
                bit=(target//div)*(2 if p % 2 else 1) % 3
                if bit > 1:
                    return None,'forbidden_native_radix_digit'
                target -= bit*co
                if bit:
                    selected.append(j)
                if ell > lo:
                    jj,pp,qq=data(ell-1)
                    jump=3**(qq-q)
                    co=(co >> (p-pp))*jump
                    div *= jump
                    j,p,q=jj,pp,qq
        if target:
            return None,'nonzero_full_conductor_remainder'
        return set(selected),None

    lo0=max(3,-(-(C-U)//D))
    hi0=C//D
    stack=[(0,0,lo0,hi0,())]
    counts=dict(nodes=0,residue_empty=0,interval_empty=0,singleton=0,completed=0,max_depth=0)
    conflicts={}
    unresolved=[]
    cycles=[]
    while stack:
        depth,S,low,high,values=stack.pop()
        counts['nodes'] += 1
        counts['max_depth']=max(counts['max_depth'],depth)
        if counts['nodes'] > node_cap:
            unresolved.append(dict(depth=depth,lo=low,hi=high,cause='node_cap'))
            unresolved.extend(dict(depth=x[0],lo=x[2],hi=x[3],cause='node_cap') for x in stack)
            break
        ell,rr,tail=frames[depth]
        low=max(low,-(-(C-S-tail)//D))
        high=min(high,(C-S)//D)
        if low > high:
            counts['interval_empty'] += 1
            continue
        if depth == n:
            if low != high or low % 2 == 0 or D*low != C-S:
                continue
            first=last=low
        else:
            if depth not in inverses:
                _,p,_=data(ell)
                _,_,q=data(rr)
                g=(1 << p)*3**q
                inverses[depth]=(g,pow(D,-1,g))
            g,inv=inverses[depth]
            res=((C-S)*inv) % g
            req(res % 2,'all full-conductor candidate minima are odd')
            first=low+(res-low) % g
            last=high-(high-res) % g
            if first > last:
                counts['residue_empty'] += 1
                continue
        if first < last:
            extend(depth)
            co=coefficients[depth]
            stack.append((depth+1,S+co,first,last,values+(1,)))
            stack.append((depth+1,S,first,last,values+(0,)))
            continue
        counts['singleton'] += 1
        selected,conflict=complete(first,S,depth,values)
        if conflict:
            conflicts[conflict]=conflicts.get(conflict,0)+1
            continue
        counts['completed'] += 1
        w=[(j+1)*A//r-j*A//r+int(j in selected)-int((j+1) % r in selected)
           for j in range(r)]
        x=first
        phases=[]
        for a in w:
            req(a > 0 and x > 0 and x % 2,'ordinary positive phases and native letters')
            phases.append(x)
            z=3*x+1
            req((z & -z) == (1 << a),'all original unit equations')
            x=z >> a
        req(x == first,'complete ordinary cyclic closure')
        cycles.append(dict(h=first,word=w,phases=phases))
    H=max(0,hi0-lo0)
    k=H.bit_length()
    depth_bound=min(n,t*k//A)
    if policy == 'left':
        req(counts['max_depth'] <= depth_bound,'proved height-width branching-depth bound')
        req(counts['nodes'] <= (1 << (depth_bound+1))-1,'proved complete cover size bound')
    return dict(r=r,A=A,variables=n,policy=policy,lo=lo0,hi=hi0,
                counts=counts,conflicts=conflicts,cycles=cycles,unresolved=unresolved,
                left_depth_bound=depth_bound,left_node_bound=(1 << (depth_bound+1))-1,
                preparation_seconds=prep,seconds=time.monotonic()-started)


def first_tests():
    out={'agreement':[],'large':[]}
    for r,A in ((3,5),(5,8),(8,13),(17,27),(29,46),(41,65),(306,485)):
        for policy in ('left','right','both'):
            a=run(r,A,policy)
            b=materialized(r,A,policy)
            req(a['counts'] == b['counts'] and a['conflicts'] == b['conflicts'],
                'streamed cover has identical branching and exact conflicts')
            req(not a['cycles'] and not a['unresolved'],'finite cell fully excluded')
            out['agreement'].append(dict(r=r,A=A,policy=policy,nodes=a['counts']['nodes']))
    for r,A in ((15601,24727),(190537,301994)):
        z=run(r,A,'left')
        req(not z['cycles'] and not z['unresolved'],'complete large-cell common-J exclusion')
        out['large'].append(z)

    return out
