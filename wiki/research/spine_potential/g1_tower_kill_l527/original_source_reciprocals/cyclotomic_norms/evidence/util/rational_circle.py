"""Exact bounded first tests of varying-prime rational circle weights."""

from fractions import Fraction as F
from functools import reduce
from math import gcd, lcm, log2
import json
from .resonant_source import OWNER, load, vp

checks = 0


def require(ok, label):
    global checks
    checks += 1
    if not ok:
        raise AssertionError(label)


def outside(n, primes):
    for p in primes:
        while n % p == 0:
            n //= p
    return n


def circle(a,b,p,q):
    D = lcm(a.denominator,b.denominator)
    A, B = int(D*a), int(D*b)
    # p^2(DX+A+B)^2+11q^2(DX+A-B)^2, all coefficients.
    first, second = A+B, A-B
    raw = [p*p*first*first+11*q*q*second*second,
           2*D*(p*p*first+11*q*q*second), D*D*(p*p+11*q*q)]
    content = reduce(gcd,raw)
    return D,A,B,raw,[n//content for n in raw],content


def compute():
    global checks
    checks = 0
    source = load("circle_source", OWNER/"main.py")
    best = []
    total = 0
    variable_prime = []
    starts = (7,27,62,2**16-1,2**32-1,48,3*2**58)
    for x0 in starts:
        C=x0+1
        blocks=source.orbit_blocks(x0,180)
        seen=set()
        for i,block in enumerate(blocks):
            if block['before'] in seen:
                break
            seen.add(block['before'])
            a,tail=source.window_data(blocks,i,i)
            b=sum(tail.values(),F(0))
            T=source.vp(b)
            K=source.vp(C+a+b)-T
            parameters={(p,q) for p in range(1,13) for q in range(1,33) if gcd(p,q)==1}
            parameters.update((1,2**k) for k in {0,1,2,max(0,K-2),K-1,K,K+1})
            winner=None
            for p,q in sorted(parameters):
                D,A,B,raw,J,content=circle(a,b,p,q)
                Q=p*p+11*q*q
                require(outside(content,(2,3,11))==outside(gcd(Q,B),(2,3,11)),
                        'every new-prime content factor paid by literal carry')
                require(source.vp(content)==(2 if p%2 and q%2 else 0),
                        'exact binary coefficient content')
                ka,kb=K+vp(p,2),1+vp(q,2)
                predicted=2*T+2*min(ka,kb)+(2 if ka==kb else 0)-source.vp(content)
                value=source.evaluate(J,C)
                require(value>0 and source.vp(value)==predicted,
                        'complete tied binary source precision')
                require(J[1]*J[1] < 4*J[0]*J[2], 'strict real positivity')
                gain=(predicted-log2(sum(map(abs,J))))/2
                row=dict(C=C,block=i,p=p,q=q,gain=gain,
                         content=content,coefficients=J,order=predicted)
                if winner is None or gain>winner['gain']:
                    winner=row
                if (x0,p,q,i) in ((48,1,2,0),(3*2**58,1,4,0)):
                    variable_prime.append(row)
                total+=1
            if len(best)<8 or C==28 and i==3:
                best.append(winner)
    require(any(outside(r['content'],(2,3,11))==59 for r in variable_prime),
            'variable-prime 59 is retained in the full coefficient content')
    return dict(checks=checks,forms=total,finite_best=best,
                          new_prime_controls=variable_prime)
