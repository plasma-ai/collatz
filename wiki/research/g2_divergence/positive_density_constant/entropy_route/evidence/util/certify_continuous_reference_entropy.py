#!/usr/bin/env python3
"""Exact adaptive-conductor entropy profile with a continuous carry reference.

Section 6 holds the proof. The bootstrap checker of Section 5 is used
unchanged. This certificate tests reference shifts s=0,...,8, retaining
the row of Section 5 as a fallback.
"""

from bisect import bisect_right
from fractions import Fraction as F
from util import certify_bootstrap_harmonic_entropy as old
from util.require import require

HORIZON=1<<30
COEFFICIENT=6*(1<<96)
SHIFTS=range(9)


def scalar_checks():
    # ln25<3.219, a_0>0.9, ln2<0.7, log_2(3)<317/200.
    require(old.exp_lower(F(3219,1000),60)>25)
    require(2*(F(1,3)+F(1,81))>F(27,40))
    require(old.exp_lower(F(7,10))>2)
    require(3**200<2**317)
    # Differential entropy of G' is ln(25/6)+38/25;
    # adding ln6 from the total entropy leaves ln25+38/25.
    require(F(3219,1000)+F(38,25)==F(4739,1000))
    require(F(300,475)==F(12,19))
    # The original infinite induction is independent of its coefficient.
    old.certify_induction()


def build_profile():
    xs,ps,prefix=[1,2],[3,7],[0,3]
    h=3
    largest=F(0)
    location=None
    rows=0
    winning={s:0 for s in range(-1,9)}
    shifts=[]
    for s in SHIFTS:
        p3=3**s
        min_r=0
        while 2**min_r<p3:
            min_r+=1
        shifts.append((s,p3,min_r))
    while h<HORIZON:
        bits=(h-1).bit_length()
        best=max(ps[-1],old.BOOTSTRAP.get(h,0))
        winner=-1
        for a in range(793,901):
            r=a*h//1000
            if not 0<r<h:
                continue
            require(10*r<=9*h)
            m=h-r
            i=bisect_right(xs,m)-1
            reciprocal_twice=prefix[i]+(m-xs[i]+1)*ps[i]
            candidates=[(-1,400*r-317*h,7*bits+128,18)]
            for s,p3,min_r in shifts:
                if r<min_r:
                    continue
                # C_s/a_0 <= [(350bits+4739)19*3^s+12000]/[900*19*3^s].
                candidates.append((s,400*r-317*(h+s),
                                   (350*bits+4739)*19*p3+12000,
                                   900*19*p3))
            for s,z,bn,bd in candidates:
                if z<=0:
                    continue
                b=min(128,z*z//(112000*r))
                tn,td=317*z+80000*r,317*z
                if tn>=m*td:
                    tn,td=m,1
                candidate=reciprocal_twice*bd*(1<<b)*td//(
                    bn*(1<<b)*td+bd*tn)
                rows+=1
                if candidate>best:
                    best,winner=candidate,s
        winning[winner]+=1
        prefix.append(prefix[-1]+(h-xs[-1])*ps[-1])
        xs.append(h)
        ps.append(best)
        next_h=min(HORIZON,(101*h+99)//100)
        ratio=F(2*next_h**7,best*COEFFICIENT)
        require(ratio<1,(h,next_h,best))
        if ratio>largest:
            largest,location=ratio,(h,next_h,best)
        h=next_h
    require(F(2,3)*2**7<COEFFICIENT)
    require(F(2,7)*3**7<COEFFICIENT)
    return xs,ps,largest,location,rows,winning
