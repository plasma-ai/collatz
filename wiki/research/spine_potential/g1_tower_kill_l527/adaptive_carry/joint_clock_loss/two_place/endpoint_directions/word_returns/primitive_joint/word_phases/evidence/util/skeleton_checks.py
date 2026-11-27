"""Exact algebra checks of S and the explicitly priced component lemma."""
from checks import require, OUT, BASE, ROOT
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json


def v2(n):
    n=abs(n)
    return (n&-n).bit_length()-1


def out(n):
    n=abs(n)
    require(n, 'n')
    n >>= v2(n)
    while n%3==0:
        n//=3
    return n


def calculate(ns,ss,aa):
    q=[(aa[i+1] << (ns[i+1]-ns[i]))-3**(ss[i+1]-ss[i])*aa[i]
       for i in range(len(aa)-1)]
    ys=[3**ss[-1]*aa[0]]+[2**ns[i]*3**(ss[-1]-ss[i+1])*x
                            for i,x in enumerate(q)]+[-2**ns[-1]*aa[-1]]
    require(sum(ys)==0, 'sum(ys) == 0')
    ids=[i for i,x in enumerate(ys) if x]
    g=gcd(*(ys[i] for i in ids));h=out(g)
    cs=[out(aa[0])]+[out(x) if x else 0 for x in q]+[out(aa[-1])]
    v=Fraction(2**v2(aa[0]))
    for i in ids[:-1]:
        v *= Fraction(cs[i],h)
    hp=max(abs(ys[i]//g) for i in ids)
    outside=1
    for i in ids:
        outside*=out(ys[i]//g)
    require(hp*v >= (1<<ns[-1])*outside, 'hp * v >= (1 << ns[-1]) * outside')
    components=0
    for mask in range(1,1<<len(ids)):
        ii=[ids[j] for j in range(len(ids)) if mask>>j&1]
        if ids[-1] not in ii or sum(ys[i] for i in ii):
            continue
        # The bound holds even before selecting an inclusion-minimal subset.
        gi=gcd(*(ys[i] for i in ii));hi=out(gi)
        vi=Fraction(2**v2(aa[0]) if 0 in ii else 1)
        for i in ii:
            if i != ids[-1]:
                vi*=Fraction(cs[i],hi)
        hi_height=max(abs(ys[i]//gi) for i in ii)
        require(vi <= v and hi_height <= hp, 'vi <= v and hi_height <= hp')
        clock=ns[-1] if 0 in ii else ns[-1]+v2(aa[-1])-v2(gi)
        o=1
        for i in ii:
            o*=out(ys[i]//gi)
        require(clock>=0 and hi_height*vi >= (1<<clock)*o, 'clock >= 0 and hi_height * vi >= (1 << clock) * o')
        components+=1
    return dict(V=str(v),H=hp,primitive=[x//g for x in ys],components=components)


def main():
    count=components=0
    for n1,n2,s1,s2 in product(range(1,4),repeat=4):
        for aa in product(range(1,9),repeat=3):
            z=calculate([0,n1,n1+n2],[0,s1,s1+s2],aa)
            components+=z['components'];count+=1
    # Refutes only the claim that bounded N implies finitely many skeletons.
    free_s=[dict(S=s,**calculate([0,1],[0,s],[1,3**s])) for s in (1,2,10,100)]
    # Shows that a crossing component can lose the entire terminal 2-clock.
    crossing=[dict(N=n,**calculate([0,1,n],[0,1,2],
                    [2,3+2**(n-1),3])) for n in (3,10,100)]
    require(count == 41472 and components == 41483, 'complete skeleton and component domain')
    result=dict(tuples=count,components=components,free_S=free_s,
                crossing=crossing)
    (OUT / 'skeleton_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
