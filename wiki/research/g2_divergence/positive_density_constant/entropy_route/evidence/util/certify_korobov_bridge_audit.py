#!/usr/bin/env python3
"""Second rational computation of the conductor intervals of Section 9.

Theorem input: Vandehey, arXiv:1606.07911v1, Theorem 5.1 and Lemma 4.2.
This recomputes the conductor intervals with code of its own; it shares
only util.require with certify_korobov_routing.py and uses the same
closed-form bounds, so it is a second implementation, not a second route.
All acceptance decisions are exact.
"""

from fractions import Fraction as F
from math import factorial
from util.require import require


def log_interval(x, terms=40):
    z=(x-1)/(x+1)
    lower=2*sum((z**(2*j+1)/F(2*j+1) for j in range(terms)),F(0))
    remainder=2*z**(2*terms+1)/(F(2*terms+1)*(1-z*z))
    return lower,lower+remainder


L2,U2=F(693147,10**6),F(693148,10**6)
L3,U3=F(1098612,10**6),F(1098613,10**6)
for number,lo,hi in [(2,L2,U2),(3,L3,U3)]:
    lower,upper=log_interval(F(number))
    require(lo<lower<upper<hi)
require(L3>1)
require(sum((F(16)**j/factorial(j) for j in range(41)),F(0)) \
       >1+5_600_000*U3)
require(F(5,2)>2)  # e>1+1+1/2, hence 2e^-20<e^-19.

# Source parameters: ord_3(2)=2 and v_3(2^4-1)=1, so M=Q=3.
require(pow(2,2,3)==1 and pow(2,1,3)!=1)
require((2**4-1)%3==0 and (2**4-1)%9!=0)

# Sharper B envelope. For alpha<=1/6, the three factors are bounded
# by9/4,5/4,7/4. For alpha=1/2, the coarser factors give54*B_prev.
require(F(9,8)**6>2)
require(F(5,4)**6>3)
require(3**5>F(7,3)**6)
require(F(945,64)<16)
require(54*3<16**2)

# A1,A2 base cases and the exact induction inequalities for every k used.
require(24*(1+3)*3+6+18<64**2)
require(24*(64+16)*7+6+18*64<128**2)
for k in range(3,13):
    require(24*(2**(k+4)+16)*2**(k+1)+6+18*2**(k+4) \
           <2**(2*k+10))


def certify(name,b,blocks,qmax,decay,abits,bbits):
    horizon=qmax+2*blocks
    lo_L=L2+(b+1)*L3
    hi_L=U2+(b+1)*U3
    alpha,gamma,nu=F(1,2),F(0),F(1)
    covered=b+2
    intervals=[]
    for k in range(13):
        require(alpha==F(1,2**(k+2)-2))
        # Each term, including the logarithmic factor, is <=exp[-decay-1].
        extra=F(decay+1)+F(16,2**k)
        lower=((nu-1)*hi_L+bbits*U2+extra)/(alpha*L3)
        upper=((1-gamma)*lo_L-(k+abits)*U2-extra)/(alpha*U3)
        left=-(-lower.numerator//lower.denominator)
        right=upper.numerator//upper.denominator
        require(left<=right)
        intervals.append([k,left,right])
        if left<=covered+1:
            covered=max(covered,right)
        alpha,gamma,nu=(
            alpha/(2*(1+alpha)),
            (1+gamma+alpha*nu)/(2*(1+alpha)),
            (1+nu)/2+(1+gamma-nu)*alpha/(2*(1+alpha)))
    require(covered>=horizon)
    margin=decay*blocks-horizon*U3
    require(margin>1>U2)
    # Thus 3^H exp[-decay*blocks]<1/2, so each unit atom>3^-H.
    require(blocks*(b+1)-horizon>1)
    # Degree K=blocks*(6*3^b+1); b>=1 makes this a small scalar check.
    require(b>=1 and F(6*blocks)+F(blocks+10,3)<3**13)
    top=19
    require(F(317,200)*(b+14)<2**top)
    return dict(name=name,b=b,blocks=blocks,qmax=qmax,horizon=horizon,
                decay=decay,intervals=intervals,covered_through=covered,
                positivity_margin=str(margin),tower_top=top)


RESULT=certify('tower19',327500,240000,3570000,19,5,4)
