"""First test of unrestricted pair choice on the mu<=3 class.

Sample primitive three-descent words, and three translated copies of an
arbitrary base with adjacent exponents (3,1),(2,2),(1,3). In the latter
family, a length(base) rotation has exactly three path disagreements.
This diagnostic has finite scope and proves no selector theorem.
"""
from math import gcd
from fractions import Fraction
import random


def check(ok,message):
    if not ok:
        raise AssertionError(message)


def numerators(es):
    k=len(es);s=0;n=0
    for j,e in enumerate(es):
        n+=3**(k-1-j)*2**s
        s+=e
    d=2**s-3**k
    if d<=0:
        return None
    ns=[];x=n
    for e in es:
        ns.append(x)
        x,rem=divmod(3*x+d,2**e)
        check(rem==0,'rotation numerator equation')
    check(x==n,'numerator return')
    return d,ns


def probe(es):
    k=len(es)
    if any(es[i:]+es[:i]==es for i in range(1,k)):
        return None
    row=numerators(es)
    if row is None:
        return None
    d,ns=row
    if min(ns)<=d:
        return None
    best=None;pair=None
    for i in range(k):
        for j in range(i+1,k):
            n=abs(ns[i]-ns[j])
            check(n>0,'primitive distinct vertices')
            n>>=(n&-n).bit_length()-1
            while n%3==0:
                n//=3
            if best is None or n<best:
                best=n;pair=[i,j]
    return dict(word=es,K=k,E=sum(es),D=d,min_core=best,
                ratio=str(Fraction(best,d)),pair=pair,
                q=d//gcd(d,*ns),minimum=str(Fraction(min(ns),d)))


def run():
    rng=random.Random(396402)
    rows=[];fail=[];best=Fraction(0);worst=None
    families={'three_descents':0,'three_copies':0}
    for trial in range(1500):
        k=rng.choice([rng.randrange(6,81),306] if trial<200 else [rng.randrange(6,81)])
        e=(3**k).bit_length()
        if e-k<3:
            continue
        # Three ascent lengths sum K-3; three descents consume E-(K-3).
        cuts=sorted(rng.sample(range(1,k-3),2))
        abc=[cuts[0],cuts[1]-cuts[0],k-3-cuts[1]]
        extra=e-k-3
        cuts2=sorted([rng.randrange(extra+1),rng.randrange(extra+1)])
        desc=[2+cuts2[0],2+cuts2[1]-cuts2[0],2+extra-cuts2[1]]
        es=[]
        for a,f in zip(abc,desc):
            es.extend([1]*a+[f])
        row=probe(es)
        if row is None:
            continue
        families['three_descents']+=1
        rows.append(row)
    for length in range(5,41):
        for trial in range(10):
            base=[rng.choice([1,2]) for _ in range(length-2)]
            es=[3,1]+base+[2,2]+base+[1,3]+base
            row=probe(es)
            if row is None:
                continue
            families['three_copies']+=1
            rows.append(row)
    for row in rows:
        value=Fraction(row['ratio'])
        if value>best:
            best=value;worst=row
        if value>=1:
            fail.append(row)
    result=dict(families=families,total=len(rows),worst_ratio=str(best),
                worst=worst,failed_count=len(fail),failures=fail[:20])
    pass
    pass

    check(families=={'three_descents':1500,'three_copies':113},'exact diagnostic sample counts')
    check(not fail,'a tested restricted selector failed')
    check(best==Fraction(139,499),'resolved worst diagnostic ratio')

    return result
