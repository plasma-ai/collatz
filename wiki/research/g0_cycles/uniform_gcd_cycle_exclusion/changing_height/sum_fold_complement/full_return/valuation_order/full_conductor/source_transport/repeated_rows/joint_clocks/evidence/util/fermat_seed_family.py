"""Symbolic exact certificate for unbounded additive all-output excess.

For every j>=1 the written proof constructs H=2^k, d=(2^H-1)/3,
and a crossing seed with word (1^(m-1),H+j), odd output 1.
Every prime of d is 1 mod 4 and ord_d(2)=H. Astronomical powers are
kept symbolic; modular exponentiation checks exactly the required
integrality. This is a seed path, not a closed source.
"""
from fractions import Fraction
from math import lcm
from pathlib import Path
import json
from seed_distance import logarithm2_3power, need, val


def parameters(j):
    m=1
    while 2**(m-1)*(2+3*2**j) >= 3**m:
        m+=1
    C=3**m-2**m-3*2**(m-1+j)
    E=3**m-2**m
    modulus=3**(m+1)
    need(0 < 3*C < 3**m, 'strict positive crossing-seed coefficient')
    target=E*pow(C,-1,modulus)%modulus
    H0,period=logarithm2_3power(target,m+1)
    need(H0 % 6 in (2,4), 'height residue is even and prime to three')
    log, kp=logarithm2_3power((H0//2) % (3**m),m)
    k=1+log
    while k<2:
        k+=kp
    need(pow(2,k,period)==H0, 'power-of-two height exists in the exact residue class')
    Bmod=pow(2,pow(2,k,period),modulus)
    need((C*Bmod-E)%modulus==0, 'symbolic crossing seed is integral')
    # B=2^(2^k) > E suffices for positivity; check by exponent comparison
    # without ever allocating that integer when k is large.
    need(k >= E.bit_length().bit_length() or 2**k >= E.bit_length(), 'positive seed at the selected H')
    need(C-E == -3*2**(m-1+j), 'terminal identity')
    need((3**m-C) == 2**m*(1+3*2**(j-1)), 'exact initial binary spacing')
    # Replay z=a*B+b symbolically, checking integrality and oddness at
    # every phase. All displayed denominators are powers of three.
    a,b=Fraction(C,modulus),Fraction(-E,modulus)
    for i in range(m):
        den=lcm(a.denominator,b.denominator)
        aa,bb=int(a*den),int(b*den)
        if den==1:
            residue=0
        else:
            phi=2*den//3
            residue=pow(2,pow(2,k,phi),den)
        need((aa*residue+bb)%den==0 and bb%2==1, 'every symbolic state is odd integral')
        if i<m-1:
            a,b=(3*a-Fraction(1,3))/2,(3*b+Fraction(1,3))/2
        else:
            need(3*a-Fraction(1,3)==-2**j and 3*b+Fraction(1,3)==0, 'exact symbolic terminal numerator')
    result=dict(j=j,m=m,C=C,E=E,k=k,
                H=f'2^{k}',H_mod_period=H0,period=period,
                seed=f'({C}*2^H-{E})/{modulus}',
                word=f'(1^{m-1}, H+{j})',output=1,
                denominator='(2^H-1)/3',actual_order='H')
    if k<=11:
        H=2**k;B=2**H;d=(B-1)//3;v=(C*B-E)//modulus
        need(0<3*v<d and v % 2==1, 'explicit seed')
        z=v; letters=[]
        for i in range(m):
            num=3*z-d;e=val(num);letters.append(e);z=num//2**e
        need(letters == [1]*(m-1)+[H+j] and z == -1, 'explicit full seed path')
        result['explicit_integer_replay']=True
    return result


def main():
    rows=[parameters(j) for j in range(1,21)]
    r=rows[1]
    need((r['m'],r['C'],r['E'],r['k'],r['H_mod_period'])==(5,19,211,67,92), 'named additive-two counterexample')
    return rows
