"""Exact universal positive-cone lift from the complete original carry.

The scalar height is fully paid. No allocation of source intervals or
outside-factor norm bound is asserted. The finite fixtures vary sources.
"""
from support import pc, require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(0)
from cone_geometry import positive_minimum


def lift(name, rows, q=3, sign=1):
    u0 = int(rows[0]['u'])
    P = K = C = 0
    previous = u0
    for row in rows:
        require(int(row['u']) == previous, "int(row['u']) == previous")
        require(q**row['D'] * previous + sign * int(row['C']) == int(row['v']) << row['k'], "q**row['D'] * previous + sign * int(row['C']) == int(row['v']) << row['k']")
        if q == 5:
            require((int(row['u']) << row['depth']) % 3 == 1, "(int(row['u']) << row['depth']) % 3 == 1")
            require((int(row['v']) << row['next_depth']) % 3 == 1, "(int(row['v']) << row['next_depth']) % 3 == 1")
        C = q**row['D'] * C + sign * int(row['C']) * (1 << K)
        P += row['D']
        K += row['k']
        previous = int(row['v'])
    require(q**P * u0 + C == previous << K, 'q**P * u0 + C == previous << K')
    require(C % 2 and u0 > 0 and u0 % 2, 'C % 2 and u0 > 0 and u0 % 2')
    modulus = 1 << K
    r = -C * pow(q**P, -1, modulus) % modulus
    require((u0-r) % modulus == 0, '(u0-r) % modulus == 0')
    A, B, certificate = positive_minimum(r, K)
    lam = F(B, C)
    mu = F(A*C-B*q**P, modulus*C)
    require(lam.denominator % 2 and mu.denominator % 2, 'lam.denominator % 2 and mu.denominator % 2')
    require(lam*q**P + mu*modulus == A, 'lam*q**P + mu*modulus == A')
    require(lam*C == B, 'lam*C == B')
    require(A*u0+B == modulus*(lam*previous+mu*u0), 'A*u0+B == modulus*(lam*previous+mu*u0)')
    require(pc.v2(lam*previous) >= 0, 'pc.v2(lam*previous) >= 0')
    if mu:
        require(pc.v2(mu*u0) >= 0, 'pc.v2(mu*u0) >= 0')
    den = math.lcm(lam.denominator, mu.denominator)
    G = math.gcd(den*A, den*B)
    g = math.gcd(A, B)
    require(G == den*g and den % 2, 'G == den*g and den % 2')
    a, b = den*A//G, den*B//G
    V = K-pc.v2(g)
    L = a*u0+b
    require(a > 0 and b > 0 and L > 0 and pc.v2(L) >= V, 'a > 0 and b > 0 and L > 0 and pc.v2(L) >= V')
    require((1 << V) <= max(a, b)*(u0+1), '(1 << V) <= max(a, b)*(u0+1)')
    gain = V-math.log2(max(a, b))
    print(name, 'K', K, 'V', V, 'height', max(a,b).bit_length(),
          'gain', round(gain, 6), 'source bits', u0.bit_length(), flush=True)
    return dict(name=name, q=q, sign=sign, N=len(rows), K=K, P=P, C=str(C),
                source=str(u0), endpoint=str(previous), residue=str(r),
                A=str(a), B=str(b), V=V, paid_gain=gain,
                height_bits=max(a,b).bit_length(), source_bits=u0.bit_length(),
                lambda_coefficient=str(lam), mu_coefficient=str(mu),
                full_coefficient_denominator=str(den), full_common_factor=str(G),
                positive_cone=certificate)
