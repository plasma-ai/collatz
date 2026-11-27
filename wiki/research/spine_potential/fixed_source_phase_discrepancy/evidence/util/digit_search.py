"""Discovery helpers for source-specific digit-root potentials.

All polynomial factorization and root disks are checked exactly. A floating
LP proposes coefficients; a rational rounding is checked by integer powers.
No horizon-uniform norm estimate is assumed or asserted.
"""

import json
import math
import warnings
from fractions import Fraction as Q
from functools import lru_cache

import numpy as np
import sympy as sp

warnings.filterwarnings("ignore", message="Unrecognized options detected")
t = sp.Symbol("t")
LOG2 = math.log(2)
CHECKS = 0


def require(ok, label):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise ArithmeticError(label)


def zadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def zmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def norm1(a):
    return abs(a[0]) + abs(a[1])


def normlo(a):
    return max(abs(a[0]), abs(a[1]))


def normup(a, den=10**8):
    square = (a[0] * a[0] + a[1] * a[1]) * den**2
    n = math.isqrt(square.numerator // square.denominator)
    if Q(n * n) < square:
        n += 1
    return Q(n, den)


def taylor(coeff, z):
    # Coefficients in increasing degree, exact Taylor coefficients at z.
    out = []
    for k in range(len(coeff)):
        v = (Q(0), Q(0))
        for j in range(len(coeff) - 1, k - 1, -1):
            v = zadd(zmul(v, z), (Q(coeff[j] * math.comb(j, k)), Q(0)))
        out.append(v)
    return out


@lru_cache(None)
def bound_factor(coeff):
    poly = sp.Poly(sum(c * t**j for j, c in enumerate(coeff)), t)
    if poly.is_cyclotomic:
        return {"cyclotomic": True, "weight": 1}
    roots = sorted(np.roots(np.array(coeff[::-1], dtype=float)), key=abs)
    for root in roots:
        if abs(root) >= 0.9999:
            continue
        center = (
            Q(round(float(root.real) * 10**8), 10**8),
            Q(round(float(root.imag) * 10**8), 10**8),
        )
        terms = taylor(coeff, center)
        for denominator in [10**5, 10**4, 1000, 100, 10]:
            radius = Q(1, denominator)
            rho = normup(center) + radius
            if rho >= 1:
                continue
            tail = norm1(terms[0]) + sum(
                norm1(terms[k]) * radius**k for k in range(2, len(terms))
            )
            linear = normlo(terms[1]) * radius
            if linear <= tail:
                continue
            # Boundary homotopy to P'(z0)(z-z0) certifies one root in disk.
            require(linear > tail, "root-disk inequality")
            require(rho < 1, "root is strictly inside unit disk")
            R = (1 + rho) / 2
            ratio = R / rho
            target = 1 / (1 - R)
            U = 1
            power = ratio
            while power <= target:
                U += 1
                power *= ratio
            # Jensen gives multiplicity < U. Use U as a convenient bound.
            require(ratio**U > target, "exact Jensen exponent bound")
            return {
                "cyclotomic": False,
                "weight": U,
                "center": [str(v) for v in center],
                "radius": str(radius),
                "rho": str(rho),
                "R": str(R),
            }
    raise ArithmeticError("No certified root disk: " + str(poly.as_expr()))


@lru_cache(None)
def factor_state(x):
    y = x + 1
    k = (y & -y).bit_length() - 1
    n = y >> k
    poly = sp.Poly(sum(((n >> j) & 1) * t**j for j in range(n.bit_length())), t)
    factor_list = sp.factor_list(poly)[1]
    product = sp.Poly(1, t)
    factors = {}
    for p, e in factor_list:
        product *= p**e
        coeff = tuple(int(c) for c in reversed(p.all_coeffs()))
        factors[coeff] = int(e)
        bound_factor(coeff)
    require(product == poly, "exact binary-polynomial factor product")
    return k, n, factors


def states(m, H, multiplier=3, constant=1):
    out = [m]
    x, p, q = m, 1, 1
    for u in range(H):
        p *= multiplier if x & 1 else 1
        q *= 2
        if p < q:
            break
        x = (multiplier * x + constant) // 2 if x & 1 else x // 2
        out.append(x)
    return out
