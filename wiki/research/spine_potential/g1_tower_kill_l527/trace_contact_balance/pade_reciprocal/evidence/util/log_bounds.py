"""Rational enclosures for the strict finite logarithmic lower bounds.

For 1<=x<=2 and t=(x-1)/(x+1), log(x)=2 sum_(j>=0)t^(2j+1)/(2j+1).
After n terms its nonnegative tail is at most
2 t^(2n+1)/((2n+1)(1-t^2)). All comparisons below are rational.
"""
from fractions import Fraction
import json
from common import ASSETS, require


def natural_bounds(x, terms=24):
    t=(x-1)/(x+1)
    require(0<=t<=Fraction(1,3), 'normalized logarithm argument')
    power=t
    lower=Fraction(0)
    for j in range(terms):
        lower+=2*power/(2*j+1)
        power*=t*t
    remainder=2*power/((2*terms+1)*(1-t*t))
    return lower,lower+remainder


def binary_bounds(x):
    require(x>0, 'positive exact squared bound')
    exponent=x.numerator.bit_length()-x.denominator.bit_length()
    y=x/Fraction(2)**exponent
    if y<1:
        exponent-=1
        y*=2
    low,high=natural_bounds(y)
    log_two_low,log_two_high=natural_bounds(Fraction(2))
    return exponent+low/log_two_high,exponent+high/log_two_low


def check(k):
    data=json.loads((ASSETS/f'decomposition_{k}.json').read_text())
    D2=Fraction(*map(int,data['D2_bound']))
    minimum=int(data['low_grade_svp']['minimum_norm2'])
    # (lambda_1/(2 sqrt(2b) D_t_bound))^2
    squared=Fraction(minimum,8*data['b'])/D2
    lo,hi=binary_bounds(squared)
    lo,hi=lo/2,hi/2
    floor=Fraction({3:-3860796,4:50306656,5:367667045}[k],10**6)
    require(lo>floor, f'k={k}: strict stated decimal lower bound')
    require(hi-lo<Fraction(1,10**15), f'k={k}: exact logarithm enclosure width')
