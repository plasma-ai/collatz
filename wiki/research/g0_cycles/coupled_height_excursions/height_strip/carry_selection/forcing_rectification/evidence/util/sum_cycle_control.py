"""First test: construct a large ordinary-S source by a controlled sum cycle.

States are odd S and H in 1..height_cap. The outgoing sum is the odd part
of 3S+1+2^H; legal next heights obey alpha+Hnext-H>=1. An odd directed
cycle with a flippable edge alpha>H supplies one antiperiodic source word.
This constructs a specified family; it is not a complete 3x+d census.
"""

import json
import sys
from fractions import Fraction as F
from pathlib import Path
from math import gcd


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def v2(x):
    need(x != 0, 'nonzero valuation input')
    return (x & -x).bit_length()-1


def rho(w):
    r = A = 0
    for e in w:
        r = 3*r + (1 << A)
        A += e
    return r


def construct(Ss, Hs, alpha, cut=None):
    t, a = len(Ss), sum(alpha)
    need(len(Hs)==len(alpha)==t and min(alpha)>0 and min(Hs)>0,
         'complete positive sum-cycle arrays')
    need(all(s>0 and s%2 for s in Ss), 'ordinary positive odd sum row')
    for i in range(t):
        need((Ss[(i+1)%t] << alpha[i])==3*Ss[i]+1+(1 << Hs[i]),
             'every literal sum forcing equation')
        need(alpha[i]+Hs[(i+1)%t]-Hs[i]>=1, 'every same-sign source exponent')
    if t % 2 == 0 or not a < 2*t or len(set(Hs)) == 1:
        return None
    cuts = [i for i in range(t) if alpha[i] > Hs[i]]
    if not cuts:
        return None
    cut = cuts[0] if cut is None else cut
    need(cut in cuts, 'chosen height seam is flippable')
    k = (cut+1) % t
    Ss, Hs, alpha = [v[k:]+v[:k] for v in (Ss,Hs,alpha)]
    w = alpha[:-1]+[alpha[-1]+Hs[0]]
    w += [alpha[i]+Hs[i+1]-Hs[i] for i in range(t-1)]+[alpha[-1]-Hs[-1]]
    need(min(w) > 0 and len(w) == 2*t and sum(w) == 2*a, 'legal source word')
    D, M = (1 << a)-3**t, (1 << a)+3**t
    need(D > 0, 'positive source conductor')
    r = rho(w)
    need(r % D == 0, 'constructed D-full source')
    d = M//gcd(M,r)
    X0 = d*r//(D*M)
    need(gcd(X0,d)==1, 'reduced ordinary source denominator')
    X, xs = X0, []
    for e in w:
        xs.append(X)
        z = 3*X+d
        need(v2(z) == e, 'every exact ordinary valuation at actual forcing')
        X = z >> e
    need(X == X0, 'complete source closure')
    m = min(xs)
    U = []
    for i in range(t):
        need(xs[i]+(xs[i+t] << Hs[i]) == d*Ss[i], 'ordinary unit-scaled S at every phase')
        U.append(xs[i]-(xs[i+t] << Hs[i]))
    need(all(F(u,d).denominator==d for u in U),
         'every signed unit trace has the same reduced denominator')
    # Exactly two strict sign changes in h around the full word prohibit
    # an odd repetition; an even repetition would force the half-height zero.
    h = Hs+[-h for h in Hs]
    need(sum(h[i]*h[(i+1) % (2*t)] < 0 for i in range(2*t)) == 2, 'primitive two-flip certificate')
    need(all(sum((w+w)[i:i+t])-a == h[i] for i in range(2*t)), 'actual half heights')
    return dict(t=t,a=a,word=w,S=Ss,H=Hs,alpha=alpha,d=str(d),X0=str(X0),
                minimum=str(F(m,d)),minimum_numerator=str(m),D_bits=D.bit_length(),M_bits=M.bit_length(),
                D=str(D),M=str(M),gM=str(gcd(M,r)),
                minimum_U=str(min(F(abs(u),d) for u in U)),
                max_U=str(max(F(abs(u),d) for u in U)))
