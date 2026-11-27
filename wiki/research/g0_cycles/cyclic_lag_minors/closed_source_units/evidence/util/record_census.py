"""Declared finite first test, not a uniform source supplier.

All positive compositions K<=12 and ceil(K log_2 3)<=A<=ceil(...)+3,
one representative per primitive rotation. No floating point comparisons.
"""

from paths import OUTPUT, REPOSITORY, require
import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
from time import monotonic
from sources import best_upper

OUT = OUTPUT


def comps(A,K):
    for cuts in combinations(range(1,A),K-1):
        p=(0,)+cuts+(A,)
        w=tuple(p[j+1]-p[j] for j in range(K))
        if any(w[j:]+w[:j]<=w for j in range(1,K)):
            continue
        yield w


def evaluate(w, best_upper_total=False):
    K,A=len(w),sum(w)
    D=2**A-3**K
    s,b=0,0
    for e in w:
        s=3*s+2**b
        b+=e
    nums=[s]
    for e in w[:-1]:
        nn=3*nums[-1]+D
        require((nn%(2**e)==0), 'record_census: nn % 2 ** e == 0')
        nums.append(nn//2**e)
    r=min(range(K),key=nums.__getitem__)
    w=w[r:]+w[:r]
    nums=nums[r:]+nums[:r]
    b=s=0
    rn=rd=1
    rungs=[]
    for j,e in enumerate(w,1):
        s=3*s+2**b
        b+=e
        if 2**b*rd>rn*3**j:
            rn,rd=2**b,3**j
            if j<K:
                d=2**b-3**j
                rho=s*pow(2**(b+1),-1,d)%d
                # All possible positive integer charges in the strict N/6 interval.
                maxkap=(s-1)//(2**(b+1))
                charges=list(range(rho if rho else d,maxkap+1,d))
                roots=[(s-2**(b+1)*kap)//d for kap in charges]
                rungs.append({'t':j,'B':b,'D':d,'S':s,'rho':rho,'maxkap':maxkap,'roots':roots})
    ballot=not rungs
    if best_upper_total:
        require((ballot), 'record_census: ballot')
        BB=[0]
        for e in w:
            BB.append(BB[-1]+e)
        for i in range(K):
            for j in range(i+1,K):
                require(((2**(BB[j]-BB[i])>3**(j-i))==(nums[j]<nums[i])), 'record_census: (2 ** (BB[j] - BB[i]) > 3 ** (j - i)) == (nums[j] < nums[i])')
    ups=[]
    if ballot:
        for i in range(1,K):
            b=s=0
            for j in range(1,K-i+1):
                s=3*s+2**b
                b+=w[i+j-1]
                if 2**b>3**j:
                    dn=nums[(i+j)%K]-nums[i]
                    if dn>0:
                        ups.append({'i':i,'j':i+j,'delta':str(F(dn,D)),
                                    'N':str(F(3*s,2**b)),'N_at_most_six':s<=2**(b+1)})
                    break
    roots=set(rungs[0]['roots']) if rungs else set()
    for rr in rungs[1:]:
        roots.intersection_update(rr['roots'])
    return {'word':w,'K':K,'A':A,'m':str(F(nums[0],D)),
            'ballot':ballot,'rungs':rungs,'joint_roots':sorted(roots),'ups':ups}


def main():
    start=monotonic()
    total={'primitive_necklaces':0,'ballot':0,'interior':0,'first_rung_pass':0,
           'two_rungs_pass':0,'joint_pass':0,'ballot_with_up':0,'ballot_with_short_up':0}
    witnesses={}
    byK={}
    for K in range(1,13):
        subtotal={k:0 for k in total}
        amin=(3**K).bit_length()
        for A in range(amin,amin+4):
            bu,_=best_upper(A,K)
            for w in comps(A,K):
                r=evaluate(w,bu)
                flags={'primitive_necklaces':True,'ballot':r['ballot'],'interior':not r['ballot'],
                       'first_rung_pass':bool(r['rungs'] and r['rungs'][0]['roots']),
                       'two_rungs_pass':sum(bool(z['roots']) for z in r['rungs'])>=2,
                       'joint_pass':len(r['rungs'])>=2 and bool(r['joint_roots']),
                       'ballot_with_up':bool(r['ups']),
                       'ballot_with_short_up':any(u['N_at_most_six'] for u in r['ups'])}
                for k,v in flags.items():
                    total[k]+=v
                    subtotal[k]+=v
                    if v and k not in ('primitive_necklaces','ballot','interior') and k not in witnesses:
                        witnesses[k]=r
        byK[K]=subtotal
        print(K,subtotal,'seconds',round(monotonic()-start,2),flush=True)
    out={'domain':'K<=12; ceil(K log2(3))<=A<=ceil(K log2(3))+3; primitive rotations',
         'total':total,'by_K':byK,'witnesses':witnesses}
    (OUT/'record_census.json').write_text(json.dumps(out,indent=2))
    print(json.dumps(out['total']),flush=True)


if __name__=='__main__':
    main()
