"""Complete fixed type tests and a distributed carry witness."""
import json
from functools import lru_cache
from fractions import Fraction as F
import numpy as np

from . import counting as c
from .core import affine, need, orbit, foundations, seed_cost


def rotation_test():
    rows=[]
    for p in range(3,21):
        for k in range(p//2+1,p+1):
            d=(1<<p)-3**k
            if d<=0:
                break
            s,_=c.arrays(p,k)
            stat=c.stats(s,d)
            need(stat['max_fiber'] < p, ('first-test anti-concentration fails',p,k,stat))
            if p<=14:
                inv2=pow(2,-1,d)
                @lru_cache(None)
                def count(L,K,r):
                    if K<0 or K>L:
                        return 0
                    if L==0:
                        return int(K==0 and r==0)
                    left=count(L-1,K,r*inv2%d)
                    right=(count(L-1,K-1,(r-3**(K-1))*inv2%d) if K else 0)
                    return left+right
                for residue in {0,1%d,stat['max_residue']}:
                    need(count(p,k,residue)==int(np.count_nonzero(s%d==residue)),
                         ('full-modulus recurrence',p,k,residue))
            rows.append([p,k,stat['max_fiber'],stat['zero']])
        c.arrays.cache_clear()
    need(len(rows) == 22 and all(row[3] == 0 for row in rows),
         'all 22 declared nonterminal-shape types')
    s,_=c.arrays(10,6)
    need(int(np.count_nonzero(s%5==0))==60 and
         int(np.count_nonzero(s%59==0))==10 and
         int(np.count_nonzero(s%295==0))==0, 'separate prime zero fibers do not intersect')
    # Derive actual control words directly from their ordinary cycles.
    controls=[]
    for m,d,start in [(3,1,1),(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        x=start; w=''
        while not w or x!=start:
            w+=str(x%2)
            x=(m*x+d)//2 if x%2 else x//2
            need(len(w)<1000,'control closure')
        a,s,q=affine(w,m); D=q-a
        rots={w[i:]+w[:i] for i in range(len(w))}
        need(len(rots)==len(w),'primitive control')
        need(all((d*affine(v,m)[1])%abs(D)==0 for v in rots),'whole zero fiber')
        controls.append(dict(m=m,d=d,start=start,p=len(w),k=w.count('1'),D=D,
                             zero_rotation_count=len(rots)))
    print(json.dumps(dict(rotation_fiber_first_test=rows,controls=controls)),flush=True)


def carry_test():
    base='0011101101011011'; target_base='00110110110011011011'
    w=base*2; v=target_base*2; d=29441
    insert={4,9,20,25}
    built=''; locations=[]
    for i,e in enumerate(w):
        if i in insert:
            built+='01'
        locations.append(len(built))
        built+=e
    need(built==v,'distributed edited word')
    xs=orbit(w,d); ys=orbit(v,d)
    need(all(x.denominator==1 for x in xs+ys),'full native integrality')
    need(all(int(x)%2==int(e) for x,e in zip(xs,w)),'source native parity')
    need(all(int(x)%2==int(e) for x,e in zip(ys,v)),'target native parity')
    M=max(xs)
    need(M==2095090 and max(ys)==433132 and M<2**len(w),'whole native heights')
    need(min(xs)>2*d,'safe pure J source')
    hs=[(x-ys[j])/2 for x,j in zip(xs,locations)]
    need(all(h.denominator==1 and 0<h<F(x,2) for h,x in zip(hs,xs)), 'finite integer carries')
    rows=[]
    for i in range(len(w)):
        j=(i+1)%len(w); r=int(j in insert); a=3**int(w[i])
        lhs=2*4**r*hs[j]
        rhs=(4**r-3**r)*(xs[j]-2*d)+3**r*a*hs[i]
        need(lhs==rhs,('coupled carry row',i))
        rows.append([i,int(xs[i]),int(hs[i]),r])
    # The retained one-step source arc begins at its actual maximum.
    j=ys.index(min(ys)); z=min(ys)
    displayed=target_base[j%len(target_base):]+target_base[:j%len(target_base)]
    need(displayed[-1]=='0','target minimum preceded by even step')
    U=displayed[:-1]; a,s,q=affine(U)
    delta=2*q-a; J=q*M-a*(M/2)-d*s; h=J/delta
    need(h==M/2-z and delta*h==J,'full signed splice divisor')
    cap_rows=[]
    for t in range(len(U)+1):
        aj,sj,qj=affine(U[:t])
        cap_rows.append((F(aj*(M/2)+d*sj,qj),F(aj,qj)))
    cap_rows.append((M,F(2)))
    low=max((cc-M)/bb for cc,bb in cap_rows)
    high=min(cc/bb for cc,bb in cap_rows)
    need(low<h<high,'every proper-arc height row')
    need(U == '1101101100110110110' and delta == 517135
         and J == 485725254370 and h == 939262
         and low == F(3200750,9) and high == 1047545,
         'distributed proper-arc certificate values')
    # Retain actual canonical ordinary/native completion costs, not raw normalization.
    cost=[seed_cost(U,d),seed_cost(U,1)]
    need([row['e'] for row in cost] == [62650,145599],
         'distributed canonical exponents')
    need([(row['maximum']['power_coefficient'], row['maximum']['constant'],
           row['maximum']['denominator']) for row in cost]
         == [(729,-23845683778560,136048896), (729,-809948160,136048896)],
         'distributed complete prefix maxima')
    print(json.dumps(dict(distributed_source=w,target=v,offset=d,source_max=int(M),
                         target_max=int(max(ys)),Q=2**len(w),carry_rows=rows,
                         retained_arc='0',U=U,Delta=delta,J=str(J),h=str(h),
                         interval=[str(low),str(high)],canonical_costs=cost)),flush=True)
    foundations()
