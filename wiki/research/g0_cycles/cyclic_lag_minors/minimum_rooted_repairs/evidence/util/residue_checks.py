"""Residue append, source charges and the signed closed-source pin."""

from fractions import Fraction as F
from itertools import product

from common import need, v2, cycle_of, rotate_to_min, first_contraction, L2171


def append_state(state, e):
    j, b, s, r, y = state
    rhs = (2**e-3*y-1)//2
    u = rhs*pow(3**(j+1),-1,2**e) % 2**e
    rn = r+2**(b+1)*u
    yn = F(3*y+1+2*3**(j+1)*u,2**e)
    need(yn.denominator == 1 and yn.numerator % 2 == 1, "odd lifted endpoint")
    sn, bn = 3*s+2**b, b+e
    direct = ((2**bn-sn)*pow(3**(j+1),-1,2**(bn+1))) % 2**(bn+1)
    need(rn == direct and 0 < rn < 2**(bn+1), "direct residue agrees with append")
    natural = v2(3*y+1)
    need((u == 0) == (natural == e), "zero wrap exactly at the natural exponent")
    if u:
        need(v2(u) == min(natural,e)-1, "wrap valuation at a mismatch")
    need(2**bn*yn == 3**(j+1)*rn+sn, "prefix affine row")
    return (j+1,bn,sn,rn,int(yn)),u


def append_and_charge_tests():
    words = 0
    for length in range(1,5):
        for word in product(range(1,5),repeat=length):
            state = (0,0,0,1,1)
            for e in word:
                state,_ = append_state(state,e)
            words += 1
    for n in range(1,20001,2):
        state, x, charge = (0,0,0,1,1), n, 0
        while 2**(state[1]+1) <= n:
            e = v2(3*x+1)
            x = (3*x+1)//2**e
            weight = 2**(state[1]+1)
            state,u = append_state(state,e)
            charge += weight*u
        need(state[3] == n and charge == n-1, "one-source digit charge")
        for _ in range(5):
            e = v2(3*x+1)
            x = (3*x+1)//2**e
            state,u = append_state(state,e)
            need(u == 0 and state[3] == n and state[4] == x, "frozen ordinary continuation")
    need(words == 340, "complete declared word grid")
    return dict(words=words, ordinary_sources=10000, frozen_continuation=5)


def pin_and_prefix_tests():
    cases = [([2],3,1), ([1,1,3],3,1), ([1,3],3,1),
             ([1,2],3,-1), ([1,1,1,2,1,1,4],3,-1),
             ([1,2],3,1), ([1,1,1,2,1,1,4],3,1),
             ([1,1,5],5,1), ([1,3,3],5,1),
             ([1,1,3],3,5), ([1,3],3,7), (list(L2171),3,1)]
    for word,mu,c in cases:
        D,_,xs = cycle_of(word,mu,c)
        k,a = len(word),sum(word)
        b,s = 0,0
        for i,x in enumerate(xs):
            pin = F(2**b,mu**i)*x
            exact = xs[0]+F(c*s,mu**i)
            need(pin == exact, "ordered affine pin identity")
            if c > 0:
                need(xs[0] <= pin < xs[0]*F(2**a,mu**k), "positive-forcing signed pin")
            else:
                need(xs[0]*F(2**a,mu**k) < pin <= xs[0], "negative-forcing pin reversal")
            s = mu*s+2**b
            b += word[i]
        need(F(c*s,mu**k) == xs[0]*F(D,mu**k), "pin at the closing seam")
    word,m = rotate_to_min(list(L2171))
    need(first_contraction(word) == (306,485), "306 first contraction is the seam")
    x,b,s,state = 27,0,0,(0,0,0,1,1)
    for j in range(1,21):
        e = v2(3*x+1)
        x = (3*x+1)//2**e
        s,b = 3*s+2**b,b+e
        state,_ = append_state(state,e)
        need(3**j > 2**b and x > 27, "minimum-retaining expanding prefix")
    need(x == 377 and state[3] == 27, "27-to-377 prefix with a frozen residue")
    return dict(native_cycles=len(cases), first_contraction=306,
                prefix_source=27, prefix_endpoint=x, prefix_length=20)
