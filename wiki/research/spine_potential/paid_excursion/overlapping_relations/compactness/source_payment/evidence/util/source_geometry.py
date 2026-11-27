"""Complete source profile and primitive optimum, with exact native arithmetic."""

from fractions import Fraction as F
from math import gcd, lcm


def need(v, s):
    if not v:
        raise RuntimeError(s)


def dot(x, y, w):
    return sum((a * b * c for a, b, c in zip(x, y, w)), F(0))


def data(m, N, a=3, sgn=1):
    x = m
    p = 1
    o = 0
    X = [x]
    O = [0]
    lam = [F(1)]
    gamma = [F(m)]
    firstdip = None
    for n in range(1, 4 * N + 1):
        z = x % 2
        x = (a * x + sgn) // 2 if z else x // 2
        o += z
        p *= a if z else 1
        if p < 1 << n and firstdip is None:
            firstdip = n
        if n % 4 == 0:
            X.append(x)
            O.append(o)
            lam.append(F(p, 1 << n))
            gamma.append(F(x) / lam[-1])
    hs = [y - x for x, y in zip(gamma, gamma[1:])]
    return X, O, lam, gamma, hs, firstdip


def bank(m, h, K, a=3, sgn=1, save=False):
    X, O, lam, gamma, hs, dip = data(m, h + K, a, sgn)
    w = [F(1, (j + 1) ** 2) for j in range(K + 1)]
    basis = []
    for i in range(h):
        v = hs[i : i + K + 1]
        for q, d in basis:
            t = dot(v, q, w) / d
            v = [x - t * y for x, y in zip(v, q)]
        d = dot(v, v, w)
        if d:
            basis.append((v, d))

    def project(v):
        v = v[:]
        for q, d in basis:
            t = dot(v, q, w) / d
            v = [x - t * y for x, y in zip(v, q)]
        return v

    one = project([F(1)] * (K + 1))
    q = project([g - m for g in gamma[: K + 1]])
    src = [m * u + v for u, v in zip(one, q)]
    aa = dot(one, one, w)
    dd = dot(src, src, w)
    rr = -dot(q, one, w) / aa if aa else None
    ee = dot(q, q, w) - aa * rr * rr if aa else None
    if aa:
        need(ee >= 0 and dd == aa * (m - rr) ** 2 + ee, 'complete source profile')
    out = dict(
        m=str(m),
        h=h,
        K=K,
        multiplier=a,
        sign=sgn,
        terminal_step=4 * (h + K),
        endpoint=str(X[-1]),
        rank=len(basis),
        live=dip is None,
        first_dip=dip,
        constant_reserve=str(aa),
        root=str(rr),
        floor=str(ee),
        reserve=str(dd),
        feasible=bool(dd),
    )
    if dd:
        beta = [w[j] * v / dd for j, v in enumerate(src)]
        need(sum((b * g for b, g in zip(beta, gamma)), F(0)) == 1, 'actual source 1')
        for i in range(h):
            need(
                sum((beta[j] * hs[i + j] for j in range(K + 1)), F(0)) == 0,
                'all carry rows',
            )
        nums = [b / l for b, l in zip(beta, lam)]
        den = lcm(*(v.denominator for v in nums))
        raw = [int(v * den) for v in nums]
        content = gcd(*raw)
        c = [v // content for v in raw]
        S = den // content
        need(sum(c[j] * X[j] for j in range(K + 1)) == S, 'primitive actual source')
        need(S % 16**h == 0, 'full endpoint source payment')
        out.update(
            energy=str(1 / dd),
            scaled_energy=str(F((m + 1) ** 2) / dd),
            scaled_float=float(F((m + 1) ** 2) / dd),
            constant_float=float(aa),
            root_float=float(rr) if rr is not None else None,
            source=str(S),
            source_quotient=str(S // 16**h),
            content=str(content),
        )
        if save:
            out.update(
                integer_vector=[str(v) for v in c],
                states=[str(v) for v in X],
                odd_counts=O,
            )
    return out
