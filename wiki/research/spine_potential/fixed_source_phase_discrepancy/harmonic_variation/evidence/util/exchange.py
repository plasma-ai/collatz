"""Exact common-conductor transport of adjacent E/O exchanges.

Counts retain the suffix's shared fine residue. The complete coarse cycles
cancel exactly; no incomplete cycle or zero-residue exception is dropped.
"""

from collections import defaultdict
from fractions import Fraction as F
from .projected import states, phi_interval, SCALE, LOG3


def E(r, q):
    return ((r + q * (r % 2)) // 2, q)


def O(r, q):
    qq = 3 * q
    v = 3 * r + 1
    return ((v + qq * (v % 2)) // 2, qq)


def pair_layer(r, q, t):
    p, Q = O(*E(r, q))
    s, QQ = E(*O(r, q))
    if not Q == QQ == 3 * q:
        raise ValueError("Failed exact obligation: Q == QQ == 3 * q")
    layer = [(p, s, Q, 0)]
    for _ in range(t):
        new = []
        for p, s, qq, v in layer:
            ep, eq = E(p, qq)
            es, esq = E(s, qq)
            op, oq = O(p, qq)
            os, osq = O(s, qq)
            if not (eq == esq and oq == osq):
                raise ValueError("Failed exact obligation: eq == esq and oq == osq")
            new.extend(((ep, es, eq, v), (op, os, oq, v + 1)))
        layer = new
    return layer


def main():
    tests = 0
    wraps = 0
    for h in range(5):
        for r, q, _ in states(h):
            Q = 3 * q
            for t in range(7):
                d = pow(2, -(t + 2), Q)
                for p, s, qq, v in pair_layer(r, q, t):
                    g = 3**v
                    if not qq == g * Q:
                        raise ValueError("Failed exact obligation: qq == g * Q")
                    cut = int(s + g * d > qq)
                    if not p == s + g * d - qq * cut:
                        raise ValueError(
                            "Failed exact obligation: p == s + g * d - qq * cut"
                        )
                    if not p % g == s % g:
                        raise ValueError("Failed exact obligation: p % g == s % g")
                    tests += 1
                    wraps += cut
    low = up = 0
    for word in range(32):
        r, q, o = (2, 3, 0)
        for i in range(5):
            if word >> i & 1:
                r, q = O(r, q)
                o += 1
            else:
                r, q = E(r, q)
        l, u = phi_interval(r, q, o)
        if word >> 3 & 1:
            low += l
            up += u
        else:
            low -= u
            up -= l
    if not low > 0:
        raise ValueError("Failed exact obligation: low > 0")
    fibers = []
    first_bad = None
    for t in range(17):
        counts = defaultdict(lambda: [0] * 9)
        for r, q, v in states(t, root=(4, 9)):
            g = 3**v
            a = r % g
            j = r // g
            if not (q == 9 * g and 0 <= j < 9):
                raise ValueError("Failed exact obligation: q == 9 * g and 0 <= j < 9")
            if v:
                if not a > 0:
                    raise ValueError("Failed exact obligation: a > 0")
            counts[v, a][j] += 1
        spread = max((max(c) - min(c) for c in counts.values()))
        complete = sum((9 * min(c) for (v, a), c in counts.items() if v > 0))
        if first_bad is None and spread > 1:
            key, c = next(
                ((key, c) for key, c in counts.items() if max(c) - min(c) > 1)
            )
            first_bad = dict(t=t, v=key[0], a=key[1], multiplicities=c)
        fibers.append(
            dict(
                t=t,
                states=2**t,
                fibers=len(counts),
                max_spread=spread,
                complete_cycle_words=complete,
                residual_words=2**t - complete,
            )
        )
    cycle = []
    for h in (2, 4, 8, 16, 32):
        r, q = (2, 3)
        for _ in range(h):
            r, q = O(*E(r, q))
        if not (r == 2 and q == 3 ** (h + 1)):
            raise ValueError("Failed exact obligation: r == 2 and q == 3 ** (h + 1)")
        lower = F(q, 2) - (h + 1) * LOG3[1] - 1
        if not lower >= F(q, 4):
            raise ValueError("Failed exact obligation: lower >= F(q, 4)")
        cycle.append(dict(h=h, n=2 * h, r=r, q=q, f_lower=str(lower)))
    if not (F(13, 10) ** 4 < 3 and F(7, 10) ** 2 < F(1, 2)):
        raise ValueError(
            "Failed exact obligation: F(13, 10) ** 4 < 3 and F(7, 10) ** 2 < F(1, 2)"
        )
    if not F(11, 10) ** 2 < F(13, 10):
        raise ValueError("Failed exact obligation: F(11, 10) ** 2 < F(13, 10)")
    if not 3 * F(7, 10) * F(23, 10) * F(11, 10) / 4 == F(5313, 4000) > 1:
        raise ValueError(
            "Failed exact obligation: 3 * F(7, 10) * F(23, 10) * F(11, 10) / 4 == F(5313, 4000) > 1"
        )
    return dict(
        pair_tests=tests,
        wraps=wraps,
        positional_counterexample=dict(
            n=5, i=3, k=0, lower=str(F(low, 16 * SCALE)), upper=str(F(up, 16 * SCALE))
        ),
        first_unit_discrepancy_failure=first_bad,
        fiber_rows=fibers,
        wordwise_energy_cycle=cycle,
    )
