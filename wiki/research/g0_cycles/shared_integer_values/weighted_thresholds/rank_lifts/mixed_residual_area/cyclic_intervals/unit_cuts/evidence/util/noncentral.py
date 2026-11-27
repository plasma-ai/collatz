"""Integer pattern packing and the complete bounded descent check."""

from __future__ import annotations

from itertools import product


def T(y, m=3, c=1):
    x = m * y + c
    e = (x & -x).bit_length() - 1
    return (x >> e, e)


def pattern_classes(nmax=5, emax=4):
    ok = 0
    for n in range(1, nmax + 1):
        for p in product(range(1, emax + 1), repeat=n):
            L = sum(p) + 1
            mod = 1 << L
            hits = []
            for y in range(1, mod, 2):
                z, good = (y, True)
                for e in p:
                    x = 3 * z + 1
                    v = (x & -x).bit_length() - 1
                    if v != e:
                        good = False
                        break
                    z = x >> e
                if good:
                    hits.append(y)
            if not len(hits) == 1:
                raise ValueError('Exact check: len(hits) == 1')
            ok += 1
    return ok


def no_cycle_below(B):
    """Every odd y in [3, B] with y = 3 mod 4 has an iterate below y (y = 1 mod 4 drops at once)."""
    worst = 0
    for y in range(3, B + 1, 4):
        z, steps = (y, 0)
        while True:
            z, _ = T(z)
            steps += 1
            if z < y:
                break
            if z == y:
                return dict(ok=False, cycle_min=y)
            if steps > 10000:
                return dict(ok=False, unresolved=y)
        worst = max(worst, steps)
    return dict(ok=True, B=B, max_steps=worst)
