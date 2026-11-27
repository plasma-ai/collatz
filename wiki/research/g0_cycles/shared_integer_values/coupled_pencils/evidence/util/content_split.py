"""Exact coefficient-content tests for L2528; no sampled-value gcds.

The proof is coefficientwise over Z. These finite tests include ramification,
partial saturation, nonprimitive inputs and genuinely mixed coefficients.
"""

from functools import lru_cache
from math import factorial, gcd

from flint import fmpq_poly, fmpz, fmpz_poly

from lane_carries import A, require
from source_diagnostics import words


@lru_cache(maxsize=None)
def cyclotomic(d):
    poly = fmpz_poly([-1] + [0] * (d - 1) + [1])
    for e in range(1, d):
        if d % e == 0:
            poly = poly // cyclotomic(e)
    return poly


def psi(d):
    poly = cyclotomic(d)
    n = poly.degree()
    return fmpz_poly([int(poly[i]) * 3**(n - i) for i in range(n + 1)])


def interpolate(values):
    result = fmpq_poly()
    falling = fmpq_poly([1])
    diff = list(values)
    for j in range(len(values)):
        result += falling * diff[0] / factorial(j)
        falling *= fmpq_poly([-j, 1])
        diff = [b - a for a, b in zip(diff, diff[1:])]
    require(all(c.denominator == 1 for c in result), 'integral resultant coefficients')
    return fmpz_poly([int(c.numerator) for c in result])


def content(anchor, observations):
    n = anchor.degree()
    first, second = observations[:2]
    if len(observations) == 2:
        poly = interpolate([int(anchor.resultant(first + t * second))
                            for t in range(n + 1)])
        for t in (-2, n + 2):
            require(poly(t) == anchor.resultant(first + t * second),
                    'out-of-grid univariate coefficient reconstruction')
        return gcd(*(int(c) for c in poly))
    require(len(observations) == 3, 'two or three observation test')
    third = observations[2]
    rows = [interpolate([int(anchor.resultant(first + t * second + s * third))
                         for t in range(n + 1)]) for s in range(n + 1)]
    coefficients = [interpolate([int(row[t]) for row in rows]) for t in range(n + 1)]
    require(all(poly.degree() <= n - t for t, poly in enumerate(coefficients)),
            'mixed coefficient total degree')
    for t, s in ((-2, n + 2), (n + 3, -1)):
        value = sum(int(poly(s)) * t**j for j, poly in enumerate(coefficients))
        require(value == anchor.resultant(first + t * second + s * third),
                'out-of-grid bivariate coefficient reconstruction')
    return gcd(*(int(c) for poly in coefficients for c in poly))


def capped_valuation(n, p, cap):
    if n == 0:
        return cap
    v = 0
    while v < cap and n % p == 0:
        n //= p
        v += 1
    return v


def inspect(word, r=2):
    word, eps, forcing = A.normalize(list(word))
    k = len(word)
    denominator, ns = A.numerators(word)
    true = gcd(denominator, ns[0])
    observations = []
    h = forcing
    for j in range(r):
        h, _ = A.stabilize(h if j == 0 else [2 * v for v in h], eps)
        observations.append(A.polynomial(h, eps))
    anchor = fmpz_poly([-3 * 2**sum(word)] + [0] * k + [1])
    whole = content(anchor, observations)
    pieces = {d: content(psi(d), observations)
              for d in range(1, k + 2) if (k + 1) % d == 0}
    for prime, exponent in fmpz(denominator).factor():
        p, cap = int(prime), int(exponent)
        true_v = capped_valuation(true, p, cap)
        true_piece = capped_valuation(pieces[1], p, cap)
        alias = sum(capped_valuation(value, p, cap)
                    for d, value in pieces.items() if d > 1)
        require(true_piece == true_v, 'exact capped true content')
        require(capped_valuation(whole, p, cap) == min(cap, true_v + alias),
                'all prime-power coefficient-content factors')
    return dict(K=k, D=denominator, g=true, Dpart=gcd(denominator, whole))


def main():
    domain = [word for word, _, _ in words(9)]
    require(len(domain) == 215, 'complete two-cell domain through K=9')
    global_word = [2, 3, 1, 1, 1, 2, 2, 1, 3, 2, 1, 1, 1, 2, 1, 2, 1]
    boundaries = [[2, 2], [1, 1, 1, 5]]
    rows = [inspect(word) for word in domain + [global_word] + boundaries]
    ramified = rows[-1]
    require((ramified['D'], ramified['g']) == (175, 5),
            'partial true five valuation at ramified upper degree five')
    mixed_words = boundaries + [[4, 1, 1, 3, 2, 1, 1, 1, 1], global_word]
    mixed = [inspect(word, 3) for word in mixed_words]
    return dict(two_state_sources=len(rows), three_state_sources=len(mixed),
                ramified_boundary=ramified)
