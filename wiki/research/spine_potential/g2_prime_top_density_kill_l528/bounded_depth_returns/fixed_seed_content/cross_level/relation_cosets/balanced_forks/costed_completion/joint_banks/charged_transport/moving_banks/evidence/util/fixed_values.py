"""Exact convex price intervals and full-content optimization for values h times powers of two."""

from math import gcd
from fractions import Fraction
import arithmetic as mb
import kernels as pk


def divisors_small(n):
    pk.check(n <= 30000000, 'stated factorization scope')
    fac = []
    p = 3
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            fac.append((p, e))
        p += 2
    if n > 1:
        fac.append((n, 1))
    out = [1]
    for p, e in fac:
        out = [d * p**k for d in out for k in range(e + 1)]
    return sorted(out)


def floor(q):
    return q.numerator // q.denominator


def ceildiv(a, b):
    return -(-a // b)


def weight(p, v, P, q):
    return [P * x + q * y for x, y in zip(p, v)]


def price(w, rho):
    return sum((abs(a) * b for a, b in zip(w, rho)))


def cost_interval(wp, wv, rho, P, B):
    cp = price(wp, rho)
    cv = price(wv, rho)
    pk.check(cv > 0, 'nonzero zero-value direction')
    roots = {floor(Fraction(-P * a, b)) for a, b in zip(wp, wv) if b}
    candidates = {j + delta for j in roots for delta in (0, 1)}
    cost = lambda q: price(weight(wp, wv, P, q), rho)
    q0 = min(candidates, key=cost)
    if cost(q0) > B:
        return None
    bound = (B + P * cp) // cv
    pk.check(-bound <= q0 <= bound, 'price triangle bound')
    lo = -bound - 1
    hi = q0
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if cost(mid) <= B:
            hi = mid
        else:
            lo = mid
    left = hi
    lo = q0
    hi = bound + 1
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if cost(mid) <= B:
            lo = mid
        else:
            hi = mid
    right = lo
    pk.check(cost(left) <= B and cost(right) <= B, 'feasible endpoints')
    pk.check(cost(left - 1) > B and cost(right + 1) > B, 'maximal price interval')
    return (left, right)


def optimize(z, bank, R, basis, B):
    rho = [sum(map(abs, pk.coeff(e, z))) for e in bank]
    Fu, Fv = [pk.mix(w, R[-1]) for w in basis]
    eu, ev = (pk.val(Fu, z), pk.val(Fv, z))
    h, s, t = mb.egcd(eu, ev)
    ho = mb.odd(h)
    if ho > 30000000:
        return dict(
            complete=False, h=h, reason='odd value gcd outside exact factor scope'
        )
    divs = divisors_small(ho)
    wp = [s * u + t * v for u, v in zip(*basis)]
    wv = [ev // h * u - eu // h * v for u, v in zip(*basis)]
    Fp = pk.mix(wp, R[-1])
    Fzero = pk.mix(wv, R[-1])
    gamma = Fzero[0]
    pk.check(
        pk.val(Fp, z) == h and Fzero == (gamma, -z * gamma) and (gamma != 0),
        'one-parameter fixed-value family',
    )
    lp = pk.mix(wp, R[0])[0]
    lv = pk.mix(wv, R[0])[0]
    maxval = B * max((Fraction(abs(pk.val(f, z)), p) for f, p in zip(R[-1], rho))) // h
    Kmax = maxval.bit_length() - 1 if maxval else -1
    best = Fraction(0)
    winner = None
    feasible = 0
    tested = 0
    for K in range(Kmax + 1):
        P = 2**K
        interval = cost_interval(wp, wv, rho, P, B)
        if interval is None:
            continue
        feasible += 1
        lo, hi = interval
        for D in divs:
            dd, inv, _ = mb.egcd(gamma, D)
            if P * Fp[0] % dd:
                continue
            step = D // dd
            residue = -(P * Fp[0] // dd) * inv % step if step > 1 else 0
            jl = ceildiv(lo - residue, step)
            jh = (hi - residue) // step
            if jl > jh:
                continue
            J = {jl, jh}
            for f, v in zip(Fp, Fzero):
                if not v:
                    continue
                root = Fraction(-P * f - residue * v, step * v)
                j = floor(root)
                J.update((max(jl, min(jh, j + d)) for d in (-1, 0, 1, 2)))
            J.update((j for j in (jl + 1, jh - 1) if jl <= j <= jh))
            for j in J:
                q = residue + step * j
                if P * lp + q * lv == 0:
                    continue
                F = tuple((P * f + q * v for f, v in zip(Fp, Fzero)))
                g = gcd(*F)
                Q = Fraction(2 ** (mb.v2(h) + K) * mb.odd(g), sum(map(abs, F)))
                tested += 1
                if Q > best:
                    w = weight(wp, wv, P, q)
                    cost = price(w, rho)
                    pk.check(cost <= B, 'charged budget')
                    pk.check(
                        pk.val(F, z) == h * P and Q == mb.Qfrac(F, z),
                        'exact primitive ratio',
                    )
                    best = Q
                    winner = dict(
                        K=K,
                        q=q,
                        value_gcd=h,
                        weights=w,
                        cost=cost,
                        content=g,
                        row=F,
                        primitive=[v // g for v in F],
                        value=h * P // g,
                        Q=pk.rat(Q),
                        initial_multiplier=P * lp + q * lv,
                    )
    return dict(
        complete=True,
        h=h,
        odd_divisors=divs,
        Kmax=Kmax,
        feasible_K=feasible,
        candidates=tested,
        winner=winner,
    )
