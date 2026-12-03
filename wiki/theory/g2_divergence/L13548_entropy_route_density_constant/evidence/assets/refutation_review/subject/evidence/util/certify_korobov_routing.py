#!/usr/bin/env python3
"""Exact rational checks for Vandehey's bound and the Collatz block bridge (Section 9).

Analytic input: J. Vandehey, arXiv:1606.07911, Theorem 5.1.
No floating-point or third-party package is used.
"""
from fractions import Fraction as F
from util.require import require


def floor(x):
    return x.numerator // x.denominator


def ceil(x):
    return -((-x.numerator) // x.denominator)


def log_interval(r, m=20):
    z = (r-1)/(r+1)
    lo = 2*sum((z**(2*j+1)/(2*j+1) for j in range(m)), F(0))
    tail = 2*z**(2*m+1)/((2*m+1)*(1-z*z))
    return lo, lo+tail


L2, U2 = F(693147, 10**6), F(693148, 10**6)
L3, U3 = F(1098612, 10**6), F(1098613, 10**6)
for r, lo, hi in [(F(2), L2, U2), (F(3), L3, U3)]:
    aa, bb = log_interval(r)
    require(lo < aa < bb < hi)
require(U3/L2 < F(317, 200))

# C(t)=1/(1-3^-t).  For alpha<=1/6 these three exact power
# inequalities imply 2^(1+alpha)<9/4, 3^alpha<5/4, C(1-alpha)<7/4.
require(F(9,8)**6 > 2)
require(F(5,4)**6 > 3)
require(3**5 > F(7,3)**6)
require(F(945,64) < 16)
# The sharper coefficient induction A_k<=2^(k+5), B_k<=16.
require(54*3 < 16**2)
require(24*(1+3)*3 + 6 + 18 < 64**2)
require(24*(64+16)*7 + 6 + 18*64 < 128**2)
for k in range(3,13):
    require(24*(2**(k+4)+16)*2**(k+1)+6+18*2**(k+4) < 2**(2*k+10))


params = []
alpha, gamma, nu = F(1,2), F(0), F(1)
for k in range(13):
    require(alpha == F(1,2**(k+2)-2))
    require(gamma+nu == 2-F(1,2**k))
    params.append((k,alpha,gamma,nu))
    gamma, nu = ((1+gamma+alpha*nu)/(2*(1+alpha)),
                 (1+nu)/2+(1+gamma-nu)*alpha/(2*(1+alpha)))
    alpha = F(1,2**(k+3)-2)


def certify(name,qmax,n,b,sigma,sharp,tower):
    H = qmax+2*n
    # exp(1)>8/3 by its first four series terms.
    require(F(8,3)**16 > 1+H*U3)
    loL, hiL = L2+(b+1)*L3, U2+(b+1)*U3
    end, rows = b+2, []
    for k,alpha,gamma,nu in params:
        logA = F(0) if k==0 else (k+(5 if sharp else 7))*U2
        logB = U3 if k==0 else (4 if sharp else 6)*U2
        threshold = sigma+1+F(16,2**k)
        lower = ceil((logB+(nu-1)*hiL+threshold)/(alpha*L3))
        upper = floor(((1-gamma)*loL-logA-threshold)/(alpha*U3))
        require(lower <= end+1, (name,k,lower,end))
        require(lower <= upper)
        require(logA+alpha*upper*U3+(gamma-1)*loL <= -threshold)
        require(logB-alpha*lower*L3+(nu-1)*hiL <= -threshold)
        end = max(end,upper)
        rows.append({"k":k,"lower":lower,"upper":upper})
    require(end >= H, (name,end,H))
    margin = n*sigma-H*U3
    require(margin > 1)
    # K=n(2*3^(b+1)+1)=(6n)*3^b+n <3^(b+13).
    require(6*n < 3**13)
    require((3**13-6*n)*3**6 > n)
    require(b >= 6)
    require(F(317,200)*(b+13)+4 < 2**tower)
    return {"name":name,"qmax":qmax,"blocks":n,"odd_length":2*n,
            "b":b,"Hmax":H,"factor_exponent":sigma,
            "sharp_coefficient_envelope":sharp,
            "conductor_intervals":rows,"covered_through":end,
            "fourier_log_margin_lower":str(margin),
            "total_valuation_less_than":f"3^{b+13}","tower_top":tower,
            "tower_log_margin":str(2**tower-F(317,200)*(b+13)-4),
            "status":"PASS"}


RESULT = certify("candidate19",3_570_000,240_000,327_500,19,True,19)
