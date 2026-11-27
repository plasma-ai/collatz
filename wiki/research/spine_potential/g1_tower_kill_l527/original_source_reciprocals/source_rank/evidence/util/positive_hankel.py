"""Complete original-source Hankel pencils with a real positive-root guard.

Exact arithmetic implementation for the complete source construction. Every determinant retains the whole source head,
both rational clearing factors, full polynomial content, and actual 2-adic
source value. Finite positive realizers are not infinite integer orbits.
"""
from fractions import Fraction as F
from math import gcd, lcm, isqrt, log2
from pathlib import Path
import json
import os
import sys
from flint import fmpz_poly, fmpq_mat, fmpq

sys.set_int_max_str_digits(0)

CHECKS=0
r=F(2,3)
q=F(2**10,3**8)
z0=F(2**38,3**27)
z1=z0*F(32,27)
c0=F(-51,5)
c1=F(56,5)*F(32,27)**5
bank=16*r**7

def require(ok,why):
    global CHECKS
    CHECKS+=1
    if not ok:raise AssertionError(why)

def choose2(k):return k*(k-1)//2

def v2(z):
    z=abs(int(z))
    require(z!=0,'finite two-adic valuation')
    return (z&-z).bit_length()-1

def eps(name,k):
    if name=='constant':return 0
    if name=='alternating':return k%2
    if name=='thue':return k.bit_count()%2
    if name=='sturmian':return isqrt(2*(k+1)**2)-isqrt(2*k*k)-1
    if name=='rudin':return (k&(k>>1)).bit_count()%2
    raise ValueError(name)

def sequence(name,end):
    f=[];E=[];s=0
    for k in range(end+1):
        s+=eps(name,k);E.append(s)
        f.append(r**s*q**choose2(k)*(c0*z0**k+c1*z1**k))
        require(f[-1]>0,'complete source deposit positive')
        require(v2(f[-1].numerator)==10*choose2(k)+38*k+s,
                'exact deposit valuation')
        require(f[-1].denominator%2==1,'odd source denominator')
    heads=[F(0)]
    for t in f:heads.append(heads[-1]+t)
    return f,E,heads

def frac_mod(z,mod):return (z.numerator*pow(z.denominator,-1,mod))%mod

def source(name,precision):
    mod=2**precision;s=0;total=0;k=0
    while True:
        s+=eps(name,k)
        t=10*choose2(k)+38*k+s
        if t>=precision:break
        term=(-51*pow(2,t,mod)*pow(5,-1,mod)*
              pow(3,-(8*choose2(k)+27*k+s),mod))%mod
        term+=(7*pow(2,t+28+5*k,mod)*pow(5,-1,mod)*
               pow(3,-(8*choose2(k)+30*k+s+15),mod))%mod
        total=(total+term)%mod;k+=1
    xi=(-(35+frac_mod(bank,mod)*total)*pow(27,-1,mod))%mod
    require((27*xi+35+frac_mod(bank,mod)*total)%mod==0,
            'one full original source relation')
    return xi,k

def det_polynomial(rows):
    n=len(rows);dp={0:fmpz_poly([1])}
    for i in range(n):
        nd={}
        for mask,p in dp.items():
            for j in range(n):
                if mask&(1<<j):continue
                sign=-1 if (mask>>(j+1)).bit_count()%2 else 1
                new=mask|(1<<j)
                value=p*rows[i][j]
                nd[new]=nd.get(new,fmpz_poly([]))+sign*value
        dp=nd
    return dp[(1<<n)-1]

def det_bareiss(rows):
    a=[list(row) for row in rows]
    n=len(a);previous=fmpz_poly([1])
    for k in range(n-1):
        pivot=a[k][k]
        require(not pivot.is_zero(),'positive principal pivot is nonzero')
        for i in range(k+1,n):
            for j in range(k+1,n):
                numerator=pivot*a[i][j]-a[i][k]*a[k][j]
                quotient,remainder=divmod(numerator,previous)
                require(remainder.is_zero(),'fraction-free polynomial division is exact')
                a[i][j]=quotient
        for i in range(k+1,n):a[i][k]=fmpz_poly([])
        previous=pivot
    return a[-1][-1]

def exact_det(rows):
    z=fmpq_mat([[fmpq(x.numerator,x.denominator) for x in row]
               for row in rows]).det()
    return F(int(z.p),int(z.q))
