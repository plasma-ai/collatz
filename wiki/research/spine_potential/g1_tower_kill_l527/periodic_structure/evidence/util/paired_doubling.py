"""Exact first test of paired return-block doubling U->UV, V->VU."""
from fractions import Fraction
from math import gcd
from random import Random


def sd(w, q):
    s, a = 0, 0
    for k in w:
        s = q*s + (1 << a)
        a += k
    return s, (1 << a) - q**len(w)


from checks import check


def trial(a, b, q, levels):
    check(len(a) == len(b) and sum(a) == sum(b), 'Unequal block clocks')
    x, y = 1 << sum(a), q**len(a)
    sa, da = sd(a,q)
    sb, db = sd(b,q)
    check(da == db, 'Denominator mismatch')
    e, total = sa-sb, sa+sb
    for r in range(1,levels+1):
        aa, bb = a+b, b+a
        sa, delta = sd(aa,q)
        sb, _ = sd(bb,q)
        last = x**(2**(r-1)) + y**(2**(r-1))
        ep, tp = e, total
        for j in range(r):
            ep *= y**(2**j) - x**(2**j)
            tp *= y**(2**j) + x**(2**j)
        check(2*sa == tp+ep and 2*sb == tp-ep, 'Doubling formula')
        check(gcd(sa,last) == gcd(e,last), 'Last factor gcd formula')
        if e and r >= 2:
            check(abs(e) < last, 'Seed bound')
            check(sa % last != 0, 'Unexpected complete cancellation')
        a,b = aa,bb
    return gcd(sa,delta), abs(delta)//gcd(sa,delta)


fixtures = [(3,(1,1,4,2,7),(10,1,1,1,2)),
            (5,(1,9,1,1,1,1),(2,1,5,2,1,3)),
            (9,(2,6,2,2,2,4,5,2,4),(3,3,8,4,2,2,2,2,3))]
for q,a,b in fixtures:
    print('fixture', q, 'two-level gcd and denominator:', trial(a,b,q,2))
rng=Random(42817)
for _ in range(1500):
    q=rng.choice((3,5,9,25,27,81,125,243))
    a=tuple(rng.randint(1,12) for _ in range(rng.randint(2,8)))
    b=list(a)
    rng.shuffle(b)
    trial(a,tuple(b),q,3)
print('1500 seeded exact formula and last-factor tests passed')

# Exact floor penalty ratio. No randomized-closure inference is tested.
from math import comb
for t,n,h in ((100,160,2),(100,476,3),(1000,15850,5)):
    ratio=Fraction(comb(n-(h-1)*t-1,t-1),comb(n-1,t-1))
    upper=Fraction(n-(h-1)*t-1,n-1)**(t-1)
    check(ratio <= upper, 'Floor count bound')
    print('floor ratio t,N,h=',t,n,h,'numerator/denominator bits=',
          ratio.numerator.bit_length(),ratio.denominator.bit_length())
