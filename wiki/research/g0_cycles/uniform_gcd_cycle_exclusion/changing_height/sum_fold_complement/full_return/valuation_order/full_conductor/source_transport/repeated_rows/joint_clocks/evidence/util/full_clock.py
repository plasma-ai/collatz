"""Exact witnesses for the full three-free denominator obstruction.

The proof is uniform in H, using the odd part of H and the fixed forbidden
divisor 5*17*257.  No denominator or seed orbit census is performed.
"""
from pathlib import Path
from itertools import combinations
import json
import sys

from joint_square_clock import inspect, need, factors


def threefree(x):
    while x%3==0:x//=3
    return x


def certificate(H):
    u=H
    while u%2==0:u//=2
    c=(1<<H)-1
    d=threefree(c)
    if d==1:
        return dict(H=H,threefree=d,type='trivial')
    if u>1:
        w=(1<<u)-1
        need(w%4==3 and w%3!=0 and d%w==0,'odd-part forbidden divisor')
        # w=3 mod4 has a prime factor 3 mod4 at odd multiplicity.
        return dict(H=H,threefree=d,type='odd-part',witness=w,odd_part=u)
    if H>=16:
        need(d%21845==0,'Fermat forbidden divisor')
        return dict(H=H,threefree=d,type='joint-clock',witness=21845)
    witness=inspect(d)
    need(witness['joint_admissible'],'small allowed full denominator')
    return dict(H=H,threefree=d,type='allowed',witness=witness['witness'])


def main():
    need(not inspect(21845)['joint_admissible'],'joint obstruction')
    rows=[certificate(H) for H in range(1,161)]
    small=[(r['H'],r['threefree']) for r in rows if r['type']=='allowed']
    need(small==[(4,5),(8,85)],'only nontrivial full exceptions')
    # Independently check the exact group criterion in a small arithmetic domain.
    checked=[]
    for H in range(3,19):
        d=threefree((1<<H)-1)
        got=inspect(d)['joint_admissible']
        need(got==(H in (4,8)),'small group comparison')
        checked.append(dict(H=H,d=d,joint=got))
    fermat=[5,17,257,65537]
    orders=[]
    for i,p in enumerate(fermat,1):
        need(factors(p) == {p:1}, 'exact trial-division primality')
        a=i+1;t=1<<i
        need(pow(2,1<<(a-1),p)==p-1 and pow(2,1<<a,p)==1,'exact Fermat binary order')
        need(pow(3,1<<(t-1),p)==p-1 and pow(3,1<<t,p)==1,'exact Fermat ternary order')
        orders.append(dict(p=p,order2=1<<a,order3=1<<t))
    subsets=[]
    for size in (2,3,4):
        for ps in combinations(fermat,size):
            prod=1
            for p in ps:prod*=p
            got=inspect(prod)
            need(got['joint_admissible']==(size==2),'every pair and no triple is compatible')
            subsets.append(dict(primes=ps,joint=got['joint_admissible'],witness=got['witness']))
    need(threefree((1<<32)-1)==5*17*257*65537,'full H32 Fermat product')
    need(inspect(257*65537)['joint_admissible'],'arithmetically sharp missing factor 255 at H32')
    out=dict(standing='author proof with exact diagnostics',
             full_exceptions=small,certificates=rows,group_checks=checked,
             fermat_orders=orders,fermat_subsets=subsets)
    return out
