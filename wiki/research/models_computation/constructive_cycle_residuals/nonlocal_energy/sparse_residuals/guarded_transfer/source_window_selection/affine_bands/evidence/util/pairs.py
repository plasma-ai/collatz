"""Complete candidate filters for subunit signed native pairs.

Candidates are a union of an exact value window and exact residue buckets.
A minimum above one is not asserted to be the global minimum.
"""

import math
import time
from gmpy2 import mpz, mpq
from .source import need, coordinates, smooth


def differences(w, first=False):
    d, rows = coordinates(w)
    size = len(rows)
    a = max(1, size.bit_length() + 3)
    b = max(1, int(math.log(size, 3)) + 2)
    m2 = mpz(1) << (a + 1)
    m3 = mpz(3) ** (b + 1)
    threshold = d * (mpz(1) << a) * mpz(3) ** b
    order = sorted(range(size), key=lambda j: rows[j][1])
    seen = set()
    fires = []
    best = None
    zeros = []

    def test(i, j):
        nonlocal best
        key = (min(i, j), max(i, j))
        if key in seen:
            return False
        seen.add(key)
        n = rows[i][1] - rows[j][1]
        if n == 0:
            zeros.append((i, j))
            return False
        z, t2, t3 = smooth(n)
        if best is None or z < best[0]:
            best = (z, i, j, t2, t3)
        if z < d:
            fires.append((i, j, t2, t3))
            return first
        return False

    stopped = False
    for ix, i in enumerate(order):
        jx = ix + 1
        while jx < size and rows[order[jx]][1] - rows[i][1] < threshold:
            if test(i, order[jx]):
                stopped = True
                break
            jx += 1
        if stopped:
            break
    if not stopped:
        for modulus in (m2, m3):
            groups = {}
            for i, (_, n) in enumerate(rows):
                groups.setdefault(int(n % modulus), []).append(i)
            for group in groups.values():
                for iidx, i in enumerate(group):
                    for j in group[iidx + 1 :]:
                        if test(i, j):
                            stopped = True
                            break
                    if stopped:
                        break
                if stopped:
                    break
            if stopped:
                break
    return dict(
        K=len(w),
        coordinates=size,
        candidate_pairs=len(seen),
        complete=not stopped,
        fires=len(fires),
        zeros=len(zeros),
        witnesses=[[[*rows[i][0]], [*rows[j][0]], t2, t3] for i, j, t2, t3 in fires],
        candidate_minimum=float(mpq(best[0], d)) if best else None,
        candidate_at=[[*rows[best[1]][0]], [*rows[best[2]][0]]] if best else None,
    )


def sums(w, name='source'):
    d, rows = coordinates(w)
    size = len(rows)
    a = size.bit_length() + 3
    b = int(math.log(size, 3)) + 2
    m2 = mpz(1) << (a + 1)
    m3 = mpz(3) ** (b + 1)
    band = d * (mpz(1) << a) * mpz(3) ** b
    order = sorted(range(size), key=lambda j: rows[j][1])
    seen = set()
    best = None
    fires = []
    t0 = time.monotonic()

    def test(i, j):
        nonlocal best
        key = (min(i, j), max(i, j))
        if key in seen:
            return
        seen.add(key)
        n = rows[i][1] + rows[j][1]
        z, t2, t3 = smooth(n)
        if best is None or z < best[0]:
            best = z, i, j, t2, t3
        if z < d:
            fires.append((i, j, t2, t3))

    for ix, i in enumerate(order):
        if rows[i][1] * 2 >= band:
            break
        for j in order[ix:]:
            if rows[i][1] + rows[j][1] >= band:
                break
            test(i, j)
    for modulus in (m2, m3):
        groups = {}
        for i, (_, n) in enumerate(rows):
            groups.setdefault(int(n % modulus), []).append(i)
        for r, group in groups.items():
            opposite = int((-r) % modulus)
            if r > opposite:
                continue
            for i in group:
                for j in groups.get(opposite, ()):
                    test(i, j)
    out = dict(
        name=name,
        K=len(w),
        coordinates=size,
        candidates=len(seen),
        fires=len(fires),
        zeros=0,
        candidate_minimum=str(mpq(best[0], d)),
        at=[list(rows[best[1]][0]), list(rows[best[2]][0])],
        levels=list(best[3:]),
        seconds=time.monotonic() - t0,
        witnesses=[
            [list(rows[i][0]), list(rows[j][0]), t2, t3] for i, j, t2, t3 in fires
        ],
    )
    return out
