"""Exact affine and phase-polynomial helpers."""
import math
from fractions import Fraction as F
from flint import fmpz_poly
from local_lifts import core

def affine_data(bits):
    """Shortcut labels from the minimum: x_i = (3^k_i m + tau_i)/2^i."""
    k, tau, out = (0, 0, [])
    for i, b in enumerate(bits):
        out.append((k, tau))
        if b:
            tau = 3 * tau + 2 ** i
            k += 1
    out.append((k, tau))
    return out

def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1

def v3(n):
    n, v = (abs(n), 0)
    while n % 3 == 0:
        n //= 3
        v += 1
    return v

def F_of_word(word, k):
    a, B, z = (sum(word), 0, {})
    for t, e in enumerate(word):
        ex = k * B - a * t
        q, r = divmod(ex, k)
        z[r] = z.get(r, 0) + F(2) ** q
        B += e
    return z

def poly_of_defect(k, defect):
    shift = max(defect) + 1
    out = [0] * (shift + 1)
    out[shift] = 1
    for r in defect:
        out[shift - r] -= 1
        out[shift - r - 1] += 1
    return out

def monomial_add(poly, exponent, coeff, k):
    q, r = divmod(exponent, k)
    poly[r] = poly.get(r, F(0)) + coeff * F(2) ** q
    if poly[r] == 0:
        del poly[r]

def norm(poly, k):
    den = math.lcm(*(v.denominator for v in poly.values()))
    vec = [int(poly.get(j, 0) * den) for j in range(k)]
    mod = fmpz_poly([-2] + [0] * (k - 1) + [1])
    return F(int(mod.resultant(fmpz_poly(vec))), den ** k)

def snorm(value, mu):
    if not value:
        return F(0)
    return F(core(value.numerator, (2, mu))[0], core(value.denominator, (2, mu))[0])
