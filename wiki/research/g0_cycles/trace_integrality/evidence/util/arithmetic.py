"""Exact carries, signed trace transport and literal window checks."""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations

import sympy

from .common import need


def compositions(length, total):
    for cuts in combinations(range(1, total), length - 1):
        pts = (0,) + cuts + (total,)
        yield tuple(pts[i + 1] - pts[i] for i in range(length))


def primitive(w):
    n = len(w)
    return not any(
        n % k == 0 and tuple(w[:k]) * (n // k) == tuple(w) for k in range(1, n)
    )


def E(w, j, i):
    n = len(w)
    return sum(w[(j + s) % n] for s in range(i))


def rho_coeffs(w):
    """coefficients of rho_w(X) in increasing degree: [X^k] = 2^E(K-1-k)."""
    K = len(w)
    return [2 ** E(w, 0, K - 1 - k) for k in range(K)]


def rho_at(w, x, m=3):
    K = len(w)
    return sum(2 ** E(w, 0, i) * x ** (K - 1 - i) for i in range(K))


def reduce_mod(coeffs, t, c2):
    """reduce poly (increasing degree) modulo X^t - c2."""
    out = [F(0)] * t
    for k, v in enumerate(coeffs):
        q, r = divmod(k, t)
        out[r] += F(v) * F(c2) ** q
    return out


def mulmat(f, t, c2):
    """matrix of multiplication by f in Q[X]/(X^t-c2), columns = f*X^j."""
    cols = []
    for j in range(t):
        prod = [F(0)] * (t + j)
        for k, v in enumerate(f):
            prod[k + j] += v
        cols.append(reduce_mod(prod, t, c2))
    return [[cols[j][i] for j in range(t)] for i in range(t)]


def solve(mat, rhs):
    n = len(rhs)
    rows = [[F(x) for x in row] + [F(rhs[i])] for i, row in enumerate(mat)]
    for col in range(n):
        piv = next((i for i in range(col, n) if rows[i][col]), None)
        if piv is None:
            return None
        rows[col], rows[piv] = rows[piv], rows[col]
        s = rows[col][col]
        rows[col] = [x / s for x in rows[col]]
        for i in range(n):
            if i != col and rows[i][col]:
                s = rows[i][col]
                rows[i] = [a - s * b for a, b in zip(rows[i], rows[col])]
    return [r[-1] for r in rows]


def transport_full(e, Vp):
    K = len(e)
    M = [[2 ** E(e, j, i) for j in range(K)] for i in range(K)]
    d = [2 ** E(Vp, 0, i) for i in range(K)]
    return solve(M, d)


def transport_ring(e, V):
    K, t, a = len(e), len(V), sum(V)
    p = K // t
    T = reduce_mod(rho_coeffs(e), t, 2**a)
    u = solve(mulmat(T, t, 2**a), [F(x) for x in rho_coeffs(V)])
    if u is None:
        return None, T, None
    # g = Psi*u, Psi = sum_s 2^(a s) X^((p-1-s) t)
    g = [F(0)] * K
    for s in range(p):
        for r in range(t):
            g[(p - 1 - s) * t + r] += F(2) ** (a * s) * u[r]
    c = [g[j] * F(2) ** E(e, 0, j) for j in range(K)]
    return c, T, u


def val(x, prime):
    if x == 0:
        return 10**9
    x = F(x)
    return sympy.multiplicity(prime, x.numerator) - sympy.multiplicity(
        prime, x.denominator
    )


def minval(vec, prime):
    return min(val(x, prime) for x in vec)


def carry(w, m=3):
    r, s = 0, 0
    for a in w:
        r = m * r + (1 << s)
        s += a
    return r


def rots(w):
    return [w[j:] + w[:j] for j in range(len(w))]


def vals(w, m=3, b=1):
    D = (1 << sum(w)) - m ** len(w)
    return tuple(F(b * carry(v, m), D) for v in rots(w))


def is_arc(v, w):
    return any(v == q[: len(v)] for q in rots(w))


def is_subseq(v, w):
    for q in rots(w):
        i = 0
        for x in q:
            if x == v[i]:
                i += 1
                if i == len(v):
                    return True
    return False


def step(x, d, m=3):
    n = m * x + d
    need(n != 0, 'nonzero literal row')
    a = (n & -n).bit_length() - 1
    return n >> a, a


def literal(w, multiplier=3, forcing=1):
    delta = (1 << sum(w)) - multiplier ** len(w)
    x = F(forcing * rho_at(w, multiplier), delta)
    if x.denominator != 1 or x <= 0:
        return None
    x = int(x)
    values = []
    for exponent in w:
        need(x & 1, 'even state in integral carry cycle')
        values.append(x)
        y, actual = step(x, forcing, multiplier)
        need(actual == exponent, 'nonliteral exponent')
        x = y
    need(x == values[0], 'nonreturning carry cycle')
    return values


def canonical(w):
    return min(w[j:] + w[:j] for j in range(len(w)))


def primitive_part(w):
    for k in range(1, len(w) + 1):
        if len(w) % k == 0 and tuple(w[:k]) * (len(w) // k) == tuple(w):
            return tuple(w[:k])
    raise RuntimeError('missing primitive part')


def scalar_census():
    e = (3, 2, 1, 1, 1, 2, 2, 2, 2, 1, 1, 3, 1, 1, 2, 2, 1, 2)
    q = 137264267
    xs = literal(e, forcing=q)
    need(xs is not None, 'changed-forcing source absent')
    result = []
    for w in compositions(6, 10):
        if not primitive(w):
            continue
        c, _, _ = transport_ring(e, w)
        need(c is not None, 'singular commissioned source')
        target = []
        for i in range(6):
            weights = [c[j] * F(2) ** (E(e, j, i) - E(w, 0, i)) for j in range(len(e))]
            need(sum(weights) == 1, 'mass row')
            actual = sum(weights[j] * xs[(j + i) % len(e)] for j in range(len(e)))
            expected = F(q * rho_at(w[i:] + w[:i], 3), 295)
            need(actual == expected, 'scalar evaluation identity')
            target.append(actual)
        coeff_five = all(z.denominator % 5 for z in c)
        integral = all(z.denominator == 1 for z in target)
        if integral:
            need(literal(w, forcing=q) == [int(z) for z in target], 'target rows')
        result.append(
            dict(
                word=w,
                coefficient_at_five=coeff_five,
                scalar_integral=integral,
                target=[str(z) for z in target],
            )
        )
    need(len(result) == 120, 'target census size')
    need(sum(r['coefficient_at_five'] for r in result) == 6, 'coefficient census')
    need(sum(r['scalar_integral'] for r in result) == 36, 'scalar census')
    return dict(source=e, forcing=q, source_values=xs, targets=result)


def window_test(source, multiplier=3, forcing=1):
    source = tuple(source)
    source_values = literal(source, multiplier, forcing)
    need(source_values is not None, 'source not literal')
    need(primitive(source), 'source not primitive')
    K = len(source)
    targets = {}
    tested = 0
    for j in range(K):
        prefix = ()
        pref_sum = 0
        carry = 0
        for t in range(1, K):
            carry = multiplier * carry + (1 << pref_sum)
            if forcing > 0:
                max_total = (forcing * carry + multiplier**t).bit_length() - 1
            else:
                max_total = (multiplier**t - 1).bit_length() - 1
            for last in range(1, max_total - pref_sum + 1):
                tested += 1
                word = prefix + (last,)
                delta = (1 << (pref_sum + last)) - multiplier**t
                if delta == 0 or forcing * carry % delta:
                    continue
                values = literal(word, multiplier, forcing)
                if values is None:
                    continue
                key = canonical(primitive_part(word))
                if key not in targets:
                    canonical_values = literal(key, multiplier, forcing)
                    targets[key] = dict(
                        word=key, values=canonical_values, source_phase=j, window=word
                    )
            if t < K - 1:
                added = source[(j + t - 1) % K]
                prefix += (added,)
                pref_sum += added
    baseline = (2,) if multiplier == 3 and forcing > 0 else (1,)
    if multiplier == 5 and forcing == 1:
        baseline = (1, 4)
    nonbaseline = [v for k, v in targets.items() if k != baseline]
    return dict(
        multiplier=multiplier,
        forcing=forcing,
        source=source,
        source_values=source_values,
        tested=tested,
        targets=list(targets.values()),
        nonbaseline=len(nonbaseline),
        above_forcing=sum(min(v['values']) > abs(forcing) for v in nonbaseline),
        at_least_three_forcing=sum(
            min(v['values']) >= 3 * abs(forcing) for v in nonbaseline
        ),
    )
