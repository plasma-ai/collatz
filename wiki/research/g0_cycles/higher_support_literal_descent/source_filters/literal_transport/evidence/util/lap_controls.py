"""Native controls and an exact finite-lap repair with unchanged windows."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from math import gcd, lcm

from .lap_algebra import literal, matrix, need, period, prefixes


def repair(w, v, c, m, b, B=None):
    K, A = len(w), sum(w)
    D = 2**A - m**K
    S, H = prefixes(w), prefixes(v)
    X, Y = literal(w, m, b), literal(v, m, b)
    k = -c[0] % K
    U = [Q(m) ** c[j] * Q(2) ** H(j - c[j]) for j in range(K)]
    if B is None:
        B = [Q(x) for x in matrix(w).inv() * __import__('sympy').Matrix(U)]
    need(min(B) >= 0 and max(B) > 0, 'nonnegative certificate')
    need(list(matrix(w) * __import__('sympy').Matrix(B)) == U, 'exact old windows')
    alpha = sum(z * Q(m) ** (-t) for t, z in enumerate(B)) / U[0]
    gamma = Y[k] - alpha * X[0]

    def bad(a, g):
        return gcd(lcm(a.denominator, g.denominator), abs(D))

    out = dict(
        source=list(w),
        target=list(v),
        carries=list(c),
        m=m,
        b=b,
        old_beta=list(map(str, B)),
        old_alpha=str(alpha),
        old_gamma=str(gamma),
        old_bad=bad(alpha, gamma),
        source_q=X[0].denominator,
        target_q=Y[0].denominator,
        rank_down=(period(v), max(abs(z) for z in Y))
        < (period(w), max(abs(z) for z in X)),
    )
    q = X[0].denominator
    if q % Y[k].denominator:
        out['repair'] = 'impossible: target conductor does not divide source conductor'
        return out
    t = max(range(K), key=lambda t: B[t] * Q(m) ** (-t))
    delta = B[t] * Q(m) ** (-t) * (Q(2**A, m**K) - 1) / U[0]
    lo, hi = sorted((alpha, alpha + delta))
    L = 1
    while (hi - lo) * L <= 2 * q:
        L *= 2
    Nx, Ny = int(q * X[0]), int(q * Y[k])
    residue = (L * Ny * pow(Nx, -1, q)) % q if q > 1 else 0
    a = residue + q * ((lo * L - residue) // q + 1)
    newalpha = Q(a, L)
    split = (newalpha - alpha) / delta
    need(0 < split < 1, 'strict positive split')
    beta = {j: z for j, z in enumerate(B) if z}
    beta[t] = B[t] * (1 - split)
    beta[t + K] = B[t] * split * 2**A
    newgamma = Y[k] - newalpha * X[0]
    need(bad(newalpha, newgamma) == 1, 'D-integral projection')
    need(
        newalpha * L == int(newalpha * L) and newgamma * L == int(newgamma * L),
        'dyadic affine coefficients',
    )
    for j in range(K):
        z = sum(bt * Q(2) ** S(j - t) for t, bt in beta.items())
        z0 = sum(B[t] * Q(2) ** S(j - t) for t in range(K))
        a0 = sum(B[t] * Q(2) ** S(j - t) * X[(j - t) % K] for t in range(K))
        a1 = sum(bt * Q(2) ** S(j - t) * X[(j - t) % K] for t, bt in beta.items())
        need(
            z == z0 == U[j] and a0 == a1,
            'every window and actual weighted average unchanged',
        )
    slope = sum(bt * Q(m) ** (-t) for t, bt in beta.items()) / U[0]
    need(slope == newalpha, 'slope from lifted support')
    aa, gg = newalpha, newgamma
    for j in range(K):
        f = v[(j + k) % K]
        need(aa * X[j] + gg == Y[(j + k) % K], 'literal target projection')
        an = aa * Q(2) ** (w[j] - f)
        gn = (m * gg + b * (1 - aa)) / 2**f
        need(
            aa * m / 2**f == an * m / 2 ** w[j]
            and (m * gg + b) / 2**f == an * b / 2 ** w[j] + gn,
            'both affine incidences',
        )
        need(bad(an, gn) == 1, 'every phase projection')
        aa, gg = an, gn
    need((aa, gg) == (newalpha, newgamma), 'full affine closure')
    out.update(
        repair='success',
        shift=t,
        split=str(split),
        beta={str(t): str(bt) for t, bt in beta.items()},
        new_alpha=str(newalpha),
        new_gamma=str(newgamma),
        new_bad=bad(newalpha, newgamma),
    )
    return out


def run():
    # The dyadic-to-integer direction of lap reduction, on a closed ordinary descent.
    w, v = (1, 1, 5), (1, 3, 3)
    S, H = prefixes(w), prefixes(v)
    X = literal(w, 5, 1)
    B = [Q(1, 2), Q(4), Q(0)]
    beta = {1: Q(4), 3: Q(64)}
    for j in range(3):
        need(
            sum(z * Q(2) ** S(j - t) for t, z in beta.items())
            == Q(5) * Q(2) ** H(j - 1),
            'integer lap realization',
        )
        need(
            sum(z * Q(2) ** S(j - t) * X[(j - t) % 3] for t, z in beta.items())
            == sum(B[t] * Q(2) ** S(j - t) * X[(j - t) % 3] for t in range(3)),
            'integer lap source values',
        )
    results = []
    for name, w, m, b in [
        ('minus5', (1, 2), 3, -1),
        ('minus17', (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ('negative5', (1, 2), 3, 1),
        ('negative17', (1, 1, 1, 2, 1, 1, 4), 3, 1),
        ('five13', (1, 1, 5), 5, 1),
        ('five17', (1, 3, 3), 5, 1),
        ('offset59', (1, 2, 1, 2, 1, 3), 3, 59),
        ('singular', (1, 2, 2, 2, 1, 2, 2, 1, 2, 1, 2, 2), 3, 1),
    ]:
        r = repair(w, w, [0] * len(w), m, b, [Q(1)] + [Q(0)] * (len(w) - 1))
        r['name'] = name + ' self'
        results.append(r)
    for name, w, v, c, m, b in [
        ('five13 actual descent', (1, 1, 5), (1, 3, 3), (0, 0, 0), 5, 1),
        ('five17 false ordinary target', (1, 3, 3), (2, 2, 3), (0, 0, 0), 5, 1),
        ('five1 false ordinary target', (1, 4), (2, 3), (0, 0), 5, 1),
        (
            'retained small carries',
            (1,) * 12 + (2, 3, 7),
            (1, 1, 2, 2, 2) * 3,
            (0, 2, 1, 0, 2) * 3,
            3,
            1,
        ),
    ]:
        r = repair(w, v, c, m, b)
        r['name'] = name
        results.append(r)
    for r in results:
        print(
            json.dumps(
                {
                    k: r[k]
                    for k in (
                        'name',
                        'repair',
                        'old_bad',
                        'source_q',
                        'target_q',
                        'rank_down',
                    )
                }
            ),
            flush=True,
        )
    return results
