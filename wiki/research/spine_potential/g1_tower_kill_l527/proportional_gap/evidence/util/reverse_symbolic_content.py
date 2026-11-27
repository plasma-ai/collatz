"""Exact finite-field upper tests for common symbolic cofactor factors.

The multiplier is a polynomial variable x. The prime is an exact reduction
prime, not a floating point or bank-residue approximation. Full rational
specialization still needs its own integer gcd, so these tests do not bound
that gcd at x=3.
"""

from __future__ import annotations

import time

from flint import nmod_poly

PRIME = 1000000007
WEIGHT = {0: 1, 3: 1, 8: 2, 11: 2, 15: 2, 16: 2}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bcoef(k, s):
    sigma = (13 * s * s + 282 * s) % 20
    e = sigma + 13 * k * k - (282 + 26 * s) * k
    u, v = divmod(e, 20)
    return WEIGHT.get(v, 0) * pow(2, u, PRIME) % PRIME


def beta(k, s, n):
    require(k >= 1, 'k >= 1')
    return (bcoef(k, s) - pow(2, 3 * n + k - 11 - s, PRIME) * bcoef(k - 1, s)) % PRIME


def monomial(c, e):
    return nmod_poly([0] * e + [c], PRIME)


def exact_div(a, b):
    q, r = divmod(a, b)
    require(not r, 'not r')
    return q


def cofactors(mat):
    """One fraction-free elimination plus exact adjugate back substitution."""
    n = len(mat)
    orig = [row[:] for row in mat]
    last = nmod_poly([1], PRIME)
    for k in range(n - 1):
        if not mat[k][k]:
            pivot = next((i for i in range(k + 1, n) if mat[i][k]))
            mat[k], mat[pivot] = (mat[pivot], mat[k])
        pivot = mat[k][k]
        for i in range(k + 1, n):
            aik = mat[i][k]
            for j in range(k + 1, n + 1):
                mat[i][j] = exact_div(pivot * mat[i][j] - aik * mat[k][j], last)
            mat[i][k] = nmod_poly([], PRIME)
        last = pivot
    v = [nmod_poly([], PRIME) for _ in range(n + 1)]
    v[n] = mat[-1][-2]
    require(v[n], 'v[n]')
    for i in range(n - 1, -1, -1):
        v[i] = exact_div(
            -sum((mat[i][j] * v[j] for j in range(i + 1, n + 1)), nmod_poly([], PRIME)),
            mat[i][i],
        )
    require(
        all(
            (
                not sum((x * y for x, y in zip(row, v)), nmod_poly([], PRIME))
                for row in orig
            )
        ),
        'all((not sum((x * y for x, y in zip(row, v)), nmod_poly([], PRIME)) for row in orig))',
    )
    return v


def order0(f):
    return next((i for i in range(f.degree() + 1) if f[i]))


def run(q):
    start = time.monotonic()
    m, p = (5 * q, q)
    n, s = divmod(m, 10)
    require(
        all((beta(k, s, n) for k in range(1, 2 * q + 1))),
        'all((beta(k, s, n) for k in range(1, 2 * q + 1)))',
    )
    mat = [
        [monomial(beta(p + i + 1 - j, s, n), i * j) for j in range(q + 1)]
        for i in range(q)
    ]
    v = cofactors(mat)
    g = v[0]
    for x in v[1:]:
        g = g.gcd(x)
    forced = monomial(1, q * (q - 1) * (q - 2) // 6)
    for j in range(1, (q - 1) // 20 + 1):
        forced *= nmod_poly(
            [-pow(2, 13 * j, PRIME)] + [0] * (10 * j - 1) + [1], PRIME
        ) ** (q - 20 * j)
    quotient = exact_div(g, forced)
    require(quotient.degree() == 0, 'quotient.degree() == 0')
    nonmon = exact_div(g, monomial(1, order0(g)))
    cyc = nmod_poly([-pow(2, 13, PRIME)] + [0] * 9 + [1], PRIME)
    count = 0
    while True:
        rem, resid = divmod(nonmon, cyc)
        if resid:
            break
        nonmon = rem
        count += 1
    out = dict(
        q=q,
        m=m,
        p=p,
        raw_degree=max((x.degree() for x in v)),
        common_zero_order=order0(g),
        common_nonzero_degree=g.degree() - order0(g),
        basic_collision_multiplicity=count,
        other_common_degree=nonmon.degree(),
        forced_divisor_degree=forced.degree(),
        additional_symbolic_degree=quotient.degree(),
        primitive_degree=max((exact_div(x, g).degree() for x in v)),
        seconds=round(time.monotonic() - start, 3),
    )
    return out
