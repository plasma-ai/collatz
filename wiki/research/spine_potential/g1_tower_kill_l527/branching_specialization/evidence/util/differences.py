"""Shift-difference repair of the common Gaussian period-two auxiliary.

Forms and all shift weights are integer polynomials in q. Costs below use
their entire coefficient norm after common monomial deflation, followed
by the full evaluated coefficient gcd. No image-only height is substituted.
"""
from flint import fmpz_poly, fmpq
from math import gcd, log2
import json
from .theta import value_mod, v2
z = fmpz_poly([0, 1])
one = fmpz_poly([1])
zero = fmpz_poly([])
q = fmpq(2, 3)

def gaussian_row(n, stride):
    row = [one]
    for k in range(1, n + 1):
        row = [(row[j] if j < len(row) else zero) + (row[j - 1].left_shift(stride * (k - j)) if j else zero) for j in range(k + 1)]
    return row

def source(r, m):
    gs = gaussian_row(m, 3)
    a, b = (zero, zero)
    for j in range(m + 1):
        exponent = 3 * ((2 * r + 1) * j - j * (j - 1) // 2)
        signed = gs[j] * (-1) ** j
        a += signed.left_shift(exponent + 2 * j) * 4 ** j
        for n in range(j, r + 1):
            base = exponent + 3 * (n - j) ** 2 + 2 * n
            b += signed.left_shift(base) * 4 ** n
            b += signed.left_shift(base + 3 * (n - j) + 2) * (2 * 4 ** n)
    return (a, b)

def difference_weights(h, upper=False, m=0):
    cs = [one]
    roots = range(m - h + 1, m + 1) if upper else range(h)
    for t in roots:
        out = [zero for _ in range(len(cs) + 1)]
        for i, c in enumerate(cs):
            out[i] -= c.left_shift(6 * t)
            out[i + 1] += c
        cs = out
    return cs

def assess(a, b, eta, prec):
    if a.is_zero() and b.is_zero():
        return dict(zero_polynomial_pair=True)

    def order(p):
        return next((i for i, c in enumerate(p.coeffs()) if c), 10 ** 9)
    monomial = min(order(a), order(b))
    a, b = (a.right_shift(monomial), b.right_shift(monomial))
    L = max(a.degree(), b.degree())
    aa, bb = (int(a(q) * 3 ** L), int(b(q) * 3 ** L))
    if aa == bb == 0:
        return dict(zero_image=True, degree=L, monomial_deflation=monomial)
    gg = gcd(aa, bb)
    aa //= gg
    bb //= gg
    residual = (aa * eta - bb) % (1 << prec)
    if not residual:
        raise ValueError('Increase precision before assigning an exact contact')
    T = v2(residual)
    abs_a = fmpz_poly([abs(c) for c in a.coeffs()])
    abs_b = fmpz_poly([abs(c) for c in b.coeffs()])
    weight = int((abs_a(q) + abs_b(q)) * 3 ** L)
    literal_cost = log2(weight) - log2(gg)
    image_cost = log2(max(abs(aa), abs(bb)))
    return dict(degree=L, monomial_deflation=monomial, contact=T, primitive_content_bits=log2(gg), literal_cost=literal_cost, image_cost=image_cost, literal_ratio=T / literal_cost, image_ratio=T / image_cost, positive_pair=aa * bb > 0, zero_at_minus_seven=-7 * aa - bb == 0)
