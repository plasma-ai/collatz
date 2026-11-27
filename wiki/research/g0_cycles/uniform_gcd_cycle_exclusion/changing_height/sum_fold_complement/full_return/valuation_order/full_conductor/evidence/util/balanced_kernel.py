"""Compact balanced reversal words and exact modular return products.

The large word is defined by floor differences; it is never materialized.
Rational logarithm enclosures certify its integer parameters. Euclidean
recursion computes the word's monodromy modulo a small prime exactly.
"""
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path



def log_interval(z,n=100):
    lo=2*sum((z**(2*k+1)/F(2*k+1) for k in range(n)),F(0))
    return lo,lo+2*z**(2*n+1)/(F(2*n+1)*(1-z*z))


def lambda_interval():
    an,ax=log_interval(F(1,5))
    bn,bx=log_interval(F(1,3))
    return an/bx,ax/bn


def parameters(r):
    lo,hi=lambda_interval()
    low=F(42*r)/hi
    high=F(42*r)/lo
    if low.numerator//low.denominator != high.numerator//high.denominator:
        raise ArithmeticError('Insufficient logarithm enclosure')
    t=low.numerator//low.denominator
    t-=(t-3)%6
    if not (0 < 42*r-hi*t and 42*r-lo*t < 6*lo):
        raise ArithmeticError('Uncertified positive gap')
    if not 71*r<t<72*r:
        raise ArithmeticError('Wrong two block lengths')
    return t,dict(gap_lower_floor_1e12=int((42*r-hi*t)*10**12),
                  gap_upper_ceil_1e12=int((42*r-lo*t)*10**12)+1)


def identity():
    return ((1,0,0),(0,1,0),(0,0,1))


def mul(A,B,p):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3))%p
                       for j in range(3)) for i in range(3))


def power(A,n,p):
    ans=identity()
    while n:
        if n&1:
            ans=mul(A,ans,p)
        A=mul(A,A,p)
        n//=2
    return ans


def mechanical(n,k,A0,A1,p,reverse=False):
    """Product along floor((i+1)k/n)-floor(ik/n), optional reversal."""
    if k==0:
        return power(A0,n,p)
    if k==n:
        return power(A1,n,p)
    q,rem=divmod(n,k)
    Z=power(A0,q-1,p)
    if reverse:
        C0=mul(Z,A1,p)
        C1=mul(A0,C0,p)
    else:
        C0=mul(A1,Z,p)
        C1=mul(C0,A0,p)
    return mechanical(k,rem,C0,C1,p,not reverse)


def block(m,H,p):
    ratio=pow(3,m,p)*pow(pow(2,m,p),-1,p)%p
    invB2=pow(pow(2,2*H,p),-1,p)
    return ((0,ratio,(ratio-1)%p),
            (ratio*invB2%p,0,(ratio-1)*invB2%p),
            (0,0,1))


def first_tests():
    p=101
    A0=((2,3,4),(5,6,7),(0,0,1))
    A1=((11,13,17),(19,23,29),(0,0,1))
    cases=0
    for n in range(1,45):
        for k in range(n+1):
            word=[(i+1)*k//n-i*k//n for i in range(n)]
            for rev in (False,True):
                result=identity()
                for x in word[::-1] if rev else word:
                    result=mul((A0,A1)[x],result,p)
                if result!=mechanical(n,k,A0,A1,p,rev):
                    raise ArithmeticError(('Mechanical product',n,k,rev))
                cases+=1
    return cases


def small_bound_test(r):
    H=42
    B=1<<H
    t,_=parameters(r)
    a=t+H*r
    m=[(i+1)*t//r-i*t//r for i in range(r)]
    gd=gcd(pow(2,a,B+1)-pow(3,t,B+1),B+1)
    gm=gcd(pow(2,a,B-1)+pow(3,t,B-1),B-1)
    g=gd*gm
    K=0
    gain=1
    vertex=0
    for _ in range(r):
        i=(vertex+1)%r
        nxt=(i+1)%r
        d=1 << (2*H+m[i]+m[nxt])
        n=3**(m[i]+m[vertex])
        R=3**m[i]-2**m[i]
        K=n*K+gain*R
        gain*=d
        vertex=nxt
    v=F(g*K,(1 << (2*a))-3**(2*t))
    start=v
    lower=F(r*(3**71-2**71),1<<237)
    minimum=v
    vertex=0
    for _ in range(r):
        i=(vertex+1)%r
        nxt=(i+1)%r
        v=(3**(m[i]+m[vertex])*v+g*(3**m[i]-2**m[i]))/(1 << (2*H+m[i]+m[nxt]))
        if not v>lower:
            raise ArithmeticError('Uniform lower bound')
        minimum=min(minimum,v)
        vertex=nxt
    if v!=start:
        raise ArithmeticError('Exact unit return')
    # Independently compare the compressed block matrix with the literal
    # two-coordinate ordinary transitions, including the reversal exponents.
    modulus=79
    normal=((3*pow(2,-1,modulus)%modulus,0,pow(2,-1,modulus)),
            (0,3*pow(2,-1,modulus)%modulus,pow(2,-1,modulus)),(0,0,1))
    low=pow(2,-1,modulus)
    high=pow(pow(2,2*H+1,modulus),-1,modulus)
    reversal=((0,3*low%modulus,low),(3*high%modulus,0,high),(0,0,1))
    direct=identity()
    for length in m:
        for _ in range(length-1):
            direct=mul(normal,direct,modulus)
        direct=mul(reversal,direct,modulus)
    low_m,high_count=divmod(t,r)
    compressed=mechanical(r,high_count,block(low_m,H,modulus),
                          block(low_m+1,H,modulus),modulus)
    if direct!=compressed:
        raise ArithmeticError('Literal/compressed monodromy mismatch')
    return dict(r=r,t=t,g=g,all_above_derived_lower_bound=True,
                normalized_minimum_approx=float(minimum),
                literal_compressed_monodromy_agrees=True)


def sum_prefix_certificate(r,t,gap,bits=180):
    if gap['gap_lower_floor_1e12']<=2*10**12:
        raise ArithmeticError('Gap must exceed two for this real bound')
    H=42
    f=(1<<H)+1
    modulus=1<<bits
    total=numerator=letters=0
    prefix=[]
    i=0
    while total<bits:
        m=(i+1)*t//r-i*t//r
        for alpha in [1]*(m-1)+[H+1]:
            numerator=(3*numerator+pow(2,total,modulus))%modulus
            total+=alpha
            letters+=1
            prefix.append(alpha)
            if total>=bits:
                break
        i+=1
    residue=(-f*numerator*pow(pow(3,letters,modulus),-1,modulus))%modulus
    upper=2*f*r
    if not upper<residue<modulus:
        raise ArithmeticError('Real/2-adic sum obstruction failed')
    return dict(bits=bits,prefix=prefix,prefix_letters=letters,
                prefix_total=total,residue=residue,
                strict_real_upper_bound=upper,
                conclusion='The actual full sum is nonintegral.')


def main():
    tests=first_tests()
    small=[small_bound_test(r) for r in (17,31,127)]
    r=(1<<127)-1
    t,gap=parameters(r)
    H=42
    B=1<<H
    a=t+H*r
    if gcd(t,r)!=1:
        raise ArithmeticError('Primitivity certificate')
    gd=gcd(pow(2,a,B+1)-pow(3,t,B+1),B+1)
    gm=gcd(pow(2,a,B-1)+pow(3,t,B-1),B-1)
    if (gd,gm)!=(5,7):
        raise ArithmeticError('Both residual guards')
    lower=F(r*(3**71-2**71),1<<237)
    if lower<=1:
        raise ArithmeticError('Countercontrol lower bound')
    lo,hi=lambda_interval()
    if not 13*hi+1<9 or not lower>F('5.785082571027265'):
        raise ArithmeticError('Exact lower-bound constants')
    p=79
    low_m,high_count=divmod(t,r)
    P,Q=pow(2,a,p),pow(3,t,p)
    mon=mechanical(r,high_count,block(low_m,H,p),block(low_m+1,H,p),p)
    numerator=(mon[0][1]*mon[1][2]+mon[0][2])%p
    if mon!=((0,71,9),(69,0,55),(0,0,1)) or numerator!=43:
        raise ArithmeticError('Retained modular witness')
    if (P-Q)%p!=16 or (P+Q)%p or (B-1)%p!=7:
        raise ArithmeticError('Witness must fail the actual difference condition')
    if (1-mon[0][1]*mon[1][0])%p:
        raise ArithmeticError('Singular affine return')
    witness=dict(prime=p,return_matrix=mon,closure_numerator=numerator,
                 failing_side='difference')
    sum_obstruction=sum_prefix_certificate(r,t,gap)
    report=dict(H=H,r=r,t=t,a=a,gcd_t_r=gcd(t,r),gd=gd,gm=gm,
                block_lengths=[low_m,low_m+1],high_blocks=high_count,
                normalized_unit_lower_bound=str(lower),gap=gap,
                nonintegrality=witness,sum_nonintegrality=sum_obstruction,
                mechanical_product_tests=tests,small_bound_tests=small)
    return report
