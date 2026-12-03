#!/usr/bin/env python3
"""Exact scalar certificate for the adaptive entropy row of Section 4.

certify() checks the 1760 interval comparisons behind J_h <= 6*2^128 h^-7,
hence E(m) <= 2^128 m^-6, and returns their number, the largest ratio to
the claimed coefficient and its location.
"""

from fractions import Fraction as Q
from functools import lru_cache
from util.certify_adaptive_entropy import A0_LO, exp_negative_upper, log_bounds
from util.require import require


# From the analytic CDF tail: E sqrt(Y)<=361*pi/(50*sqrt(78))<13/5.
# The usual elementary bounds pi<22/7 and sqrt(78)>44/5 suffice.
require(Q(44,5)**2<78)
require(361*Q(22,7)/(50*Q(44,5))<Q(13,5))
# Jitter plus the Gaussian entropy bound: 2*pi*e*(2+1/12)<40.
require(2*Q(22,7)*Q(11,4)*(2+Q(1,12))<40)
require(log_bounds(Q(540))[1]+Q(13,10)<8)


@lru_cache(None)
def factor_upper(m):
    require(m>=1)
    log_hi=log_bounds(Q(m))[1]
    return (log_hi+16)/(2*A0_LO*m)+exp_negative_upper(Q(5*m,256))


def certify():
    coefficient=6*(1<<128)
    require(2*100**7<coefficient)
    require(12**7*(1+Q(1,100*12**7))**7*factor_upper(100*12**7)<1)
    maximum=Q(0)
    location=None
    comparisons=0
    for a in range(100,1200,5):
        upper_j=2*min(Q(1),factor_upper(a//12))
        for i in range(8):
            ratio=upper_j*((a+5)*12**i)**7/coefficient
            require(ratio<1,(a,i))
            comparisons+=1
            if ratio>maximum:
                maximum,location=ratio,(a,i)
            upper_j*=min(Q(1),factor_upper(a*12**i))
    return comparisons,maximum,location
