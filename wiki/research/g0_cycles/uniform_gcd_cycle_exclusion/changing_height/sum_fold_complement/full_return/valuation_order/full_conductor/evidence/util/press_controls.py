"""Closed rational controls for deliberately weakened sum-height tests."""
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from sum_cycles import is_primitive

HERE = Path(__file__).parent


def cycle(word):
    n, b = len(word), sum(word)
    N, A = 0, 0
    for i, alpha in enumerate(word):
        N += 3**(n-1-i) * (1 << A)
        A += alpha
    D = (1 << b)-3**n
    z = start = Fraction(N,D)
    values = []
    for alpha in word:
        values.append(z)
        numerator = 3*z.numerator+z.denominator
        actual = (numerator & -numerator).bit_length()-1
        if actual != alpha:
            raise ArithmeticError('Wrong valuation')
        z = (3*z+1)/(1 << alpha)
    if z != start or len(set(values)) != len(word):
        raise ArithmeticError('Not a primitive closed cycle')
    return values, N, D


def check(h,u,v):
    word = [1]*u+[h+1]+[2]*v
    values,N,D = cycle(word)
    if min(values) <= 1:
        raise ArithmeticError('Does not stay above one')
    f = (1 << h)+1
    b, n = sum(word), len(word)
    M = (1 << b)+3**n
    delta = values[0].denominator
    if f%delta == 0:
        raise ArithmeticError('Unexpected actual SH counterexample')
    return dict(H=h,normal_ones=u,normal_twos=v,word=word,n=n,b=b,
                minimum=str(min(values)), maximum=str(max(values)),
                largest_exponent=max(word), numerator=N,D=D,M=M,
                gcd_sum_guard=gcd(D,f),gcd_difference_guard=gcd(M,f-2),
                actual_denominator=delta,
                actual_sum_denominator=(f*values[0]).denominator,
                anti_order_test=pow(2,h,delta),
                values=[str(x) for x in values])


def paired_control(h,u,v):
    # Cut immediately after the unique reversal. Both normal blocks have
    # the same ordinary exponents; the last two exponents are 2H+1 and 1.
    beta = [2]*v+[1]*u+[h+1]
    values,N,D = cycle(beta)
    n,b = len(beta),sum(beta)
    B = 1 << h
    M = (1 << b)+3**n
    small = Fraction(N*(3**n+(1 << (b-h))),D*M)
    large = Fraction(N*(3**n+(1 << (b+h))),D*M)
    literal = [2]*v+[1]*u+[2*h+1]+[2]*v+[1]*u+[1]
    if not is_primitive(literal):
        raise ArithmeticError('Paired return not primitive')
    x,start = large,large
    source = []
    for i,alpha in enumerate(literal):
        source.append(x)
        numerator = 3*x.numerator+x.denominator
        if (numerator & -numerator).bit_length()-1 != alpha:
            raise ArithmeticError('Paired source valuation')
        x = (3*x+1)/(1 << alpha)
        if i == n-1 and x != small:
            raise ArithmeticError('Half swap')
    if x != start or len(set(source)) != 2*n or min(source)<=1:
        raise ArithmeticError('Primitive positive source check')
    for i in range(n):
        height=sum((literal+literal)[i:i+n])-b
        if abs(height)!=h:
            raise ArithmeticError('Height check')
        left,right=source[i],source[i+n]
        oriented_large,oriented_small=max(left,right),min(left,right)
        if (oriented_large+B*oriented_small)/(B+1) != values[i]:
            raise ArithmeticError('Actual common sum')
    return dict(H=h,K=2*n,A=2*b,gcd_K_A=gcd(2*n,2*b),
                minimum_source=str(min(source)),
                source_denominator=source[0].denominator,
                sum_denominator=((B+1)*values[0]).denominator,
                difference_denominator=((B-1)*Fraction(N,M)).denominator,
                actual_difference_grid_denominator=Fraction(N,M).denominator,
                actual_sum_grid_denominator=values[0].denominator,
                literal_word=literal,source=[str(x) for x in source])


def main():
    rows = [check(4,8,9), check(42,74,8)]
    if rows[0]['n'] != 18 or rows[0]['b'] != 31 or rows[0]['gcd_sum_guard'] != 17:
        raise ArithmeticError('Wrong comparison totals')
    if rows[1]['gcd_sum_guard'] <= 1 or rows[1]['gcd_difference_guard'] <= 3:
        raise ArithmeticError('Residual guard control failed')
    return dict(sum=rows, paired=paired_control(42,74,8))
