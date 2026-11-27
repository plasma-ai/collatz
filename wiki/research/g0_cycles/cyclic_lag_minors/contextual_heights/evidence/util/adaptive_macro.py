"""At most three unabsorbed odd runs with a variable contracting dictionary.

Core tokens are any seven odd exponents totaling twelve, or any single
exponent e>=2. This includes arbitrarily long even tails and removes the
fixed-total divisibility restriction. Conditional minimum bounds reduce
the whole class to exact (A,K) comparisons and a finite ordinary check.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
import time

from paths import OUTPUT, INPUTS, SOURCE_ASSETS
HERE = OUTPUT
import affine_guard as ag
from boundary_check import log_piece
from all_blocks import D,SMAX,FBAR,MINIMUM
from macro_minimum import verify_small_ordinary


def main():
    started=time.monotonic()
    maxK=1949999
    lam0=F(MINIMUM*D-SMAX,(MINIMUM+1)*D)
    ag.require(F(3,4)**5<lam0 and F(3,2)*F(3,4)**2<1,'M <= 2L+5r-1')
    ag.require(F(1,64)<lam0**3,'at most six choices of A for each K')
    ag.require(maxK+1<2**21 and 105*(18441+6*21)+53<maxK+1,
               'conditional all-period bound K<1950000')
    const_num=(3*FBAR)**7; const_den=D**7
    ag.require(const_num<(1<<44)*const_den,'charged constant below 2^44')
    # Exact elementary atanh series, with outward tails. No imported
    # floating-point assertion about log_2 3 enters the test.
    l2,h2=log_piece(F(1,3)); l32,h32=log_piece(F(1,5))
    lo=(l2+l32)/h2; hi=(h2+h32)/l2
    Q=1<<80
    p=(lo.numerator*Q)//lo.denominator
    ag.require(p==(hi.numerator*Q)//hi.denominator,'outward dyadic log bracket')
    ag.require(F(p,Q)<lo<hi<F(p+1,Q),'strict bracket for log_2 3')
    low=high=0; mingap=Q; minimizer=None
    for K in range(1,maxK+1):
        low+=p; high+=p+1
        ag.require(low>>80==high>>80,'no ambiguous nearest integer in finite K range')
        # The smallest positive A-K*upper is at A=ceil(K log_2 3).
        gap=Q-(high%Q)
        if gap<mingap:
            mingap=gap; minimizer=K
    # For 0<g<=1, 1-2^-g >= g/4, since ln2>1/2 and
    # 1-exp(-s)>=s/2 for 0<=s<=1. Larger A only increases delta.
    b=max(0,(4*Q).bit_length()-mingap.bit_length())
    while mingap*(1<<b)<4*Q:
        b+=1
    ag.require(F(mingap,4*Q)>=F(1,1<<b),'uniform outward lower bound on delta')
    # delta^7*2^L < (3 Fbar)^7 < 2^44, so L < 44+7b.
    reducedK=min(maxK,15*(44+7*b)+98)
    rows=[]; threeK=1
    for K in range(1,reducedK+1):
        threeK*=3
        minA=threeK.bit_length()
        lowerL=max(0,(K-98+14)//15)
        for A in range(minA,minA+6):
            den=1<<A; delta_num=den-threeK
            if F(threeK,den)<lam0**3:
                continue
            if const_den*delta_num**7*(1<<lowerL) >= const_num*(1<<(7*A)):
                continue
            height=F(3*FBAR*den,D*delta_num)-1
            rows.append({'A':A,'K':K,'minimum_required_ones':lowerL,
                         'run_start_upper':str(height),'integer_upper':math.floor(height)})
    ag.require(rows,'exact finite total remainder')
    largest=max(rows,key=lambda r:r['integer_upper'])
    bound=largest['integer_upper']
    ag.require(len(rows)==4153 and bound==76006,'declared complete total remainder')
    ag.require((largest['A'],largest['K'])==(2593,1636),'extremal run-start height')
    ag.require(bound<2000000,'finite ordinary verification within declared ceiling')
    ordinary=verify_small_ordinary(bound)
    out={'dictionary':['any one exponent e>=2','any seven positive exponents totaling twelve'],
         'unabsorbed_one_runs_at_most':3,
         'conditional_minimum_hypothesis':'m < (2^18433/3) K^(17/3)',
         'initial_K_bound':maxK,'log2_3_dyadic_numerator':str(p),'log2_3_dyadic_denominator_bits':80,
         'all_rounding_comparisons_checked':maxK,'minimum_gap_numerator':str(mingap),
         'minimum_gap_K':minimizer,'delta_lower_power_of_two':b,
         'reduced_K_bound':reducedK,'surviving_totals':rows,
         'largest_height_case':largest,'ordinary_verification':ordinary,
         'wall_seconds':time.monotonic()-started}
    (HERE/'adaptive_macro.json').write_text(json.dumps(out,indent=2))
    print('PASS adaptive dictionary, initial K',maxK,'delta > 2^-',b,'reduced K',reducedK,
          'totals',len(rows),'largest height case',largest,'ordinary',ordinary,
          'seconds',time.monotonic()-started,flush=True)


if __name__=='__main__':
    main()
