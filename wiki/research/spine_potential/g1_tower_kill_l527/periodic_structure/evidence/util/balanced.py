"""Exact tests of the primitive balanced-word denominator theorem."""
from fractions import Fraction
from math import gcd
from random import Random


from checks import check


def sd(w,q):
    s,a=0,0
    for k in w:
        s=q*s+(1<<a)
        a+=k
    return s,(1<<a)-q**len(w)


def balanced(n,t):
    return tuple((i+1)*n//t-i*n//t for i in range(t))


def rotations(w):
    return {w[i:]+w[:i] for i in range(len(w))}


def verify(n,t,q):
    w=balanced(n,t)
    g=gcd(n,t)
    n0,t0=n//g,t//g
    w0=balanced(n0,t0)
    check(w==w0*g, 'Primitive repetition')
    s0,d0=sd(w0,q)
    check(gcd(s0,d0)==1, 'Primitive balanced numerator shares a factor')
    s,d=sd(w,q)
    check(Fraction(s,d).denominator==abs(d0), 'Wrong reduced denominator')
    if t0>1:
        k,r=divmod(n0,t0)
        low=balanced(r,t0)
        upper=tuple(((i+1)*r+t0-1)//t0-(i*r+t0-1)//t0 for i in range(t0))
        check(upper in rotations(low), 'Upper word is not a rotation')
        wa=(low[-1],)+low[:-1]
        wb=(upper[-1],)+upper[:-1]
        wa=tuple(k+x for x in wa);wb=tuple(k+x for x in wb)
        sa,da=sd(wa,q);sb,db=sd(wb,q)
        check(wa in rotations(w0) and wb in rotations(w0), 'Rotation mismatch')
        check(abs(sa-sb)==(1<<k)*q**(t0-2), 'Not a unit difference')
        check(da==db==d0, 'Rotated denominator mismatch')
    return w,s,d


rng=Random(1076202)
for _ in range(3000):
    q=rng.choice((3,5,9,25,27,81,125,243,729,181))
    t=rng.randint(1,100)
    n=rng.randint(t,15*t)
    verify(n,t,q)
print('3000 exact primitive-denominator and rotation-difference tests passed')

found=set()
for base,sign in ((3,1),(3,-1),(5,1)):
    for depth in range(1,11):
        q=base**depth
        for t in range(1,31):
            # Only the candidate N next to log2(Q^t) can have |Delta|=1.
            e=(q**t).bit_length()
            for n in (e-1,e):
                if n<t:
                    continue
                w,s,d=verify(n,t,q)
                p=Fraction(sign*s,d)
                if p>0 and p.denominator==1:
                    g=gcd(n,t)
                    found.add((base,sign,depth,balanced(n//g,t//g),int(p)))
expected={(3,1,1,(2,),1),(3,-1,1,(1,),1),
          (3,-1,1,(1,2),5),(3,-1,2,(3,),1)}
check(found==expected,'Unexpected balanced integer cycle')
print('Finite check of algebraic classification:',sorted(found))
