"""Exact pure-power evaluation optimum under an l1 raw-weight budget.

No independent row normalization. A common content can be removed without
changing the budget. The full determinant and all divisor classes are used.
The v range is closed by |evaluation| <= budget * max |row evaluation|.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import gcd

from forks import odd, v2, xgcd
from sympy import factorint


@lru_cache(None)
def certified_factor(n):
    """Certify all primes by the elementary full n-1 Lucas criterion."""
    factors = tuple(((int(p), int(e)) for p, e in factorint(n).items()))
    prod = 1
    for p, e in factors:
        if not p >= 2:
            raise AssertionError('Exact obligation: p >= 2')
        if p > 2:
            if not p % 2:
                raise AssertionError('Exact obligation: p % 2')
            for q, _ in certified_factor(p - 1):
                for a in range(2, min(p, 10000)):
                    if (
                        pow(a, p - 1, p) == 1
                        and gcd(pow(a, (p - 1) // q, p) - 1, p) == 1
                    ):
                        break
                else:
                    raise AssertionError(('uncertified factor', p, q))
        prod *= p**e
    if not prod == n:
        raise AssertionError('Exact obligation: prod == n')
    return factors


def ceildiv(n, d):
    if not d > 0:
        raise AssertionError('Exact obligation: d > 0')
    return -(-n // d)


def setup(F, G, z):
    h = gcd(gcd(*F), gcd(*G))
    F = [x // h for x in F]
    G = [x // h for x in G]
    e1, e2 = (F[0] * z + F[1], G[0] * z + G[1])
    E, u, v = xgcd(e1, e2)
    D = F[0] * G[1] - F[1] * G[0]
    lam = D // E
    A0 = u * F[0] + v * G[0]
    if not (abs(lam) % 2 == 1 and F[0] % 2 == G[0] % 2 == 1):
        raise AssertionError(
            'Exact obligation: abs(lam) % 2 == 1 and F[0] % 2 == G[0] % 2 == 1'
        )
    N = abs(lam)
    while gcd(N, E) > 1:
        N //= gcd(N, E)
    fac = dict(certified_factor(N))
    ds = [1]
    for p, e in fac.items():
        ds = [d * p**k for d in ds for k in range(e + 1)]
    ds.sort()
    moduli = [(d, A0 * pow(E, -1, d) % d if d > 1 else 0) for d in ds]
    return dict(
        F=F,
        G=G,
        z=z,
        h=h,
        E=E,
        D=D,
        lam=lam,
        A0=A0,
        N=N,
        factors=fac,
        moduli=moduli,
        l=v2(E),
        e1=e1,
        e2=e2,
    )


def candidate(S, a, e):
    F, G = (S['F'], S['G'])
    z = S['z']
    f = [a, e - z * a]
    if gcd(*f) != 1:
        return None
    pre = [a * S['e2'] - G[0] * e, F[0] * e - a * S['e1']]
    g = gcd(*pre)
    w = [x // g for x in pre]
    R = [w[0] * x + w[1] * y for x, y in zip(F, G)]
    rg = gcd(*R)
    if not [x // rg for x in R] in (f, [-x for x in f]):
        raise AssertionError(
            'Exact obligation: [x // rg for x in R] in (f, [-x for x in f])'
        )
    return dict(
        primitive=f,
        e=e,
        weights=w,
        cost=sum(map(abs, w)),
        Q=Fraction(e, sum(map(abs, f))),
    )


def pure_opt(S, C):
    best = None
    vmax = (C * max(abs(S['e1']), abs(S['e2']))).bit_length() - 1
    e1, e2 = (S['e1'], S['e2'])
    A1, A2 = (S['F'][0], S['G'][0])
    z = S['z']
    classes = 0
    for v in range(vmax + 1):
        e = 2**v
        for d, r0 in S['moduli']:
            K = C * 2 ** min(v, S['l']) * d
            lo, hi = (None, None)
            valid = True
            for s, t in product((-1, 1), repeat=2):
                coef = s * e2 - t * e1
                rhs = K - (-s * A2 + t * A1) * e
                if coef > 0:
                    value = rhs // coef
                    hi = value if hi is None else min(hi, value)
                elif coef < 0:
                    value = ceildiv(-rhs, -coef)
                    lo = value if lo is None else max(lo, value)
                elif rhs < 0:
                    valid = False
                    break
            if not valid or lo > hi:
                continue
            r = r0 * e % d
            mod = d
            if v:
                if r % 2 == 0:
                    r += d
                mod = 2 * d
            jlo = ceildiv(lo - r, mod)
            jhi = (hi - r) // mod
            if jlo > jhi:
                continue
            j = (e - z * r) // (z * mod)
            js = {min(jhi, max(jlo, j)), min(jhi, max(jlo, j + 1))}
            for jj in js:
                a = r + mod * jj
                R = candidate(S, a, e)
                if not (R is not None and R['cost'] <= C):
                    raise AssertionError(
                        "Exact obligation: R is not None and R['cost'] <= C"
                    )
                expected = 2 ** min(v, S['l']) * gcd(S['lam'], S['E'] * a - S['A0'] * e)
                pre = [a * e2 - A2 * e, A1 * e - a * e1]
                if not gcd(*pre) == expected:
                    raise AssertionError('Exact obligation: gcd(*pre) == expected')
                if best is None or R['Q'] > best['Q']:
                    best = R
            classes += 1
    return dict(
        best=best,
        precision_cap=vmax,
        feasible_classes=classes,
        proved_global=best is not None and best['Q'] > Fraction(z, 3),
    )


def brute_pure(S, C):
    out = None
    for u in range(C + 1):
        for v in range(-C + u, C - u + 1):
            if not 1 <= u + abs(v) <= C or gcd(u, v) != 1:
                continue
            F = [u * x + v * y for x, y in zip(S['F'], S['G'])]
            g = gcd(*F)
            f = [x // g for x in F]
            e = S['z'] * f[0] + f[1]
            if e and odd(e) == 1:
                Q = Fraction(abs(e), sum(map(abs, f)))
                if out is None or Q > out:
                    out = Q
    return out


def first_costs(S):

    def search(threshold):

        def qualifies(C):
            O = pure_opt(S, C)
            return O['best'] is not None and O['best']['Q'] > threshold

        lo, hi = (0, 1)
        while not qualifies(hi):
            hi *= 2
        while hi - lo > 1:
            m = (lo + hi) // 2
            if qualifies(m):
                hi = m
            else:
                lo = m
        return (hi, pure_opt(S, hi))

    first, pure = search(Fraction(0))
    threshold, global_result = search(Fraction(S['z'], 3))
    return dict(
        first_power_budget=first,
        first=pure,
        threshold_budget=threshold,
        threshold=global_result,
    )
