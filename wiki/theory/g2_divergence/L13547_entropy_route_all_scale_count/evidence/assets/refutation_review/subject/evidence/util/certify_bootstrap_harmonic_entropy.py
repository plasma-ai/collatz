#!/usr/bin/env python3
"""Exact E(m)<=2^97 m^-6 certificate with a checked 17-digit bootstrap (Section 5).

check_bootstrap(path) reads the output of the guarded integer kernel
certify_small_digit_information.cpp run through level 17.  All profile
decisions and scalar checks are exact integer or rational arithmetic.
"""

from bisect import bisect_right
from fractions import Fraction as Q
import re
from util.require import require

HORIZON=1<<30
COEFFICIENT=6*(1<<97)
BOOTSTRAP={3:9,4:12,5:16,6:20,7:24,8:29,9:34,10:40,
           11:46,12:53,13:61,14:69,15:79,16:89,17:100}


def exp_lower(x,terms=40):
    term=Q(1)
    total=Q(1)
    for k in range(1,terms+1):
        term*=x/k
        total+=term
    return total


require(exp_lower(Q(7,10))>2)
require(exp_lower(Q(51,10))>162)
require(2*(Q(1,3)+Q(1,81))>Q(27,40))
require(3**200<2**317)
require(3*(Q(1,3)**2+Q(2,3)**2)-1==Q(2,3))
require(3*sum((Q(a,21)**2 for a in (2,8,11)),Q(0))-1==Q(2,7))


def check_bootstrap(path):
    data=path.read_text()
    require('PASS: exact interval kernel and information bounds.' in data)
    matches=re.findall(r'level=(\d+) J_upper=(\d+)/(\d+)',data)
    levels={}
    for h,numerator,denominator in matches:
        h,numerator,denominator=map(int,(h,numerator,denominator))
        require(h not in levels and denominator>0 and numerator>0)
        levels[h]=(numerator,denominator)
    require(all(h in levels for h in range(1,18)))
    for h,p in BOOTSTRAP.items():
        numerator,denominator=levels[h]
        require(p*numerator<=2*denominator,(h,p))


def certify_profile():
    xs=[1,2]
    ps=[3,7]
    prefix=[0,3]
    largest=Q(0)
    location=None
    checked=0
    improvements=0
    h=3
    while h<HORIZON:
        bits=(h-1).bit_length()
        budget_num=7*bits+128
        best=max(ps[-1],BOOTSTRAP.get(h,0))
        for a in range(793,901):
            r=a*h//1000
            if not 0<r<h:
                continue
            require(10*r<=9*h)
            m=h-r
            z=400*r-317*h
            if z<=0:
                continue
            b=min(128,z*z//(112000*r))
            i=bisect_right(xs,m)-1
            harmonic_twice=prefix[i]+(m-xs[i]+1)*ps[i]
            # Sum of all missing-conductor probabilities, using their
            # geometric decay across the digit row, is <=T*2^-b,
            # T=min(m,1+80000*r/(317*z)).
            tail_num=317*z+80000*r
            tail_den=317*z
            if tail_num>=m*tail_den:
                tail_num=m
                tail_den=1
            candidate=harmonic_twice*18*(1<<b)*tail_den//(
                budget_num*(1<<b)*tail_den+18*tail_num)
            checked+=1
            if candidate>best:
                best=candidate
                improvements+=1
        prefix.append(prefix[-1]+(h-xs[-1])*ps[-1])
        xs.append(h)
        ps.append(best)
        next_h=min(HORIZON,(101*h+99)//100)
        ratio=Q(2*next_h**7,best*COEFFICIENT)
        require(ratio<1,(h,next_h,best))
        if ratio>largest:
            largest,location=ratio,(h,next_h,best)
        h=next_h
    require(Q(2,3)*2**7<COEFFICIENT)
    require(Q(2,7)*3**7<COEFFICIENT)
    return len(xs)-2,checked,improvements,largest,location


def certify_induction():
    # The coarser m*worst-tail estimate suffices in the infinite tail.
    require(2*160000**2<=81*HORIZON)
    require(8*6**8*Q(7*30+153,18)<HORIZON)
    require(2*(7*30+153)>7*31+153)
    require(Q(COEFFICIENT,6)==1<<97)
