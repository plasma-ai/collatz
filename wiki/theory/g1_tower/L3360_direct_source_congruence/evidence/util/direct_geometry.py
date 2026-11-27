"""Exact direct-congruence geometry and analytic-repair countermodels.

Author checks, not an independent verification. No external packages needed.
"""

from fractions import Fraction as F
from math import gcd, isqrt, log2
from pathlib import Path
import json

HERE = Path(__file__).parent
from tools import Checker, evidence_parser
CHECKER = Checker(quiet=True)

def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def v2(n):
    check(n != 0, "valuation is finite")
    n = abs(n)
    return (n & -n).bit_length() - 1


def norm(w, S):
    u, v = w
    return abs(u - F(v, S)) + abs(F(v, S))


def quadratic(w, z, S):
    u, v = w
    p, q = z
    return (u - F(v, S)) * (p - F(q, S)) + F(v * q, S * S)


def gauss(rows, S):
    b = [list(w) for w in rows]
    for _ in range(10000):
        if quadratic(b[1], b[1], S) < quadratic(b[0], b[0], S):
            b.reverse()
        r = quadratic(b[0], b[1], S) / quadratic(b[0], b[0], S)
        k = (r + F(1, 2)).numerator // (r + F(1, 2)).denominator
        if k == 0:
            return b
        b[1] = [b[1][j] - k * b[0][j] for j in range(2)]
    raise RuntimeError("Gauss failed to terminate")


def actual_minimum(Y, S, e, guard=1):
    """Exact active one-norm minimum; guard is 1 or an odd prime.

    A positive value is k*2**e. For each k the cost is convex in u,
    decreasing up to k*2**e/(Y+S), increasing afterwards. The first
    k supplies a finite, rigorously bounded list of remaining k.
    """
    m = 2**e
    Z = Y + S

    def pair(k):
        t = F(k * m, guard * Z)
        j = t.numerator // t.denominator
        return [(guard * i, k * m - Y * guard * i) for i in (j, j + 1)]

    best = min(pair(1), key=lambda w: norm(w, S))
    cap = norm(best, S) * Z / m
    cap = cap.numerator // cap.denominator
    for k in range(1, cap + 1):
        if guard > 1 and k % guard == 0:
            continue
        for w in pair(k):
            if norm(w, S) < norm(best, S):
                best = w
    check((best[0] * Y + best[1]) % m == 0, "actual congruence")
    check(best[0] * Y + best[1] != 0, "actual root excluded")
    if guard > 1:
        check(best[0] % guard == 0 and best[1] % guard != 0, "prime guard")
    check(norm(best, S) * Z >= m, "integer ceiling")
    g = gcd(*best)
    check(g >> v2(g) == 1, "an exact minimum has no odd endpoint content")
    return best


def geometry_tests():
    # Exhaustive bounded-coordinate check. Every vector no dearer than our
    # candidate satisfies |u|<=D and |v|<=S*D; no search tail is omitted.
    for Y in range(1, 9):
        for S in (F(1, 2), F(1), F(3), F(7, 2)):
            for e in range(1, 6):
                for guard in (1, 3, 5):
                    best = actual_minimum(Y, S, e, guard)
                    D = norm(best, S)
                    umax = D.numerator // D.denominator
                    vv = S * D
                    vmax = vv.numerator // vv.denominator
                    for u in range(-umax, umax + 1):
                        for v in range(-vmax, vmax + 1):
                            value = u * Y + v
                            if not value or value % 2**e:
                                continue
                            if guard > 1 and (u % guard or not v % guard):
                                continue
                            check(norm((u, v), S) >= D, "complete bounded search agrees")

    rows = []
    for Y, S in ((28, F(5)), (98, F(17)), (22, F(9)), (16, F(3))):
        for e in (8, 16, 32, 64, 128):
            m = 2**e
            Z = Y + S
            ell2 = F(Y * Y + Z * Z, S * S)
            dual2 = Y * Y + Z * Z
            reduced = gauss([(1, -Y), (0, m)], S)
            if m * S > dual2:
                check(reduced[0] in ([1, -Y], [-1, Y]), "root pinning above exact threshold")
            for guard in (1, 3, 5):
                w = actual_minimum(Y, S, e, guard)
                cost = norm(w, S) * Z
                # Nearest admissible u to the continuous optimum gives this
                # deliberately nonsharp but uniform additive upper bound.
                check(cost <= m + guard * Z * (1 + 2 * Y / S), "bounded active overshoot")
                rows.append(dict(Y=Y, S=str(S), e=e, guard=guard,
                                 u=str(w[0]), v=str(w[1]),
                                 cost=str(cost), margin=e-log2(cost),
                                 shortest_is_root=reduced[0] in ([1,-Y],[-1,Y])))

    # Odd content multiplies, rather than cancels from, the precision/cost
    # ratio. These directions obey the prime guard at a=3.
    e, rho, w = 2, 2, (15, 10)
    g = gcd(*w)
    primitive = tuple(t // g for t in w)
    check((w[0]*rho+w[1]) % 2**e == 0, "odd-content example belongs to Gamma")
    check((primitive[0]*rho+primitive[1]) % 2**e == 0, "odd-content division retains precision")
    D = norm(w, F(1))
    check(F(2**(e-v2(g)), D/g) == F(2**e, D) * (g >> v2(g)),
          "correct primitive gain including odd content")
    return rows
