"""First test of a whole affine B->U suffix; no phase/carry box.
Declared source patterns only, and the entire prescribed target word is decoded.
"""

from __future__ import annotations

from fractions import Fraction as F

from .closed_arithmetic import rho, v2q
from .extension_support import require


def row(lab):
    D = 0
    K = A = 0
    for s in lab:
        D = 3 ** (s + 2) * D + (0, 1, 5)[s] * 2**A
        K += s + 2
        A += s + 4
    return (K, A, D)


def decode(k, a, r):
    if a < k or r < 3**k - 2**k or r % 2 == 0 or (r % 3 == 0):
        return None
    de = 2**a - 3**k
    y = F(r, de)
    start = y
    ev = []
    sm = 0
    for _ in range(k):
        z = 3 * y + 1
        if not z:
            return None
        e = v2q(z)
        if e < 1:
            return None
        sm += e
        if sm > a:
            return None
        ev.append(e)
        y = z / 2**e
    if sm == a and y == start:
        require(rho(ev) == r, 'rho(ev) == r')
        return ev
    return None


def attempt(lab):
    K, A, D = row(lab)
    k = K + 7
    a = A - 1
    r = 3 * 2 ** (A - 1) + 17 * D - 10710 * 3**K
    return decode(k, a, r)


def run():
    out = []
    checked = 0
    seen = set()
    positive = 0
    families = []
    for s in (1, 2):
        for a in range(1, 11):
            for b in range(1, 129):
                families.append((f'{s}^a0^b1', [s] * a + [0] * b + [1], a, b, 0))
    for a in range(1, 7):
        for c in range(1, 7):
            for b in range(1, 65):
                families.append(
                    ('1^a2^c0^b1', [1] * a + [2] * c + [0] * b + [1], a, b, c)
                )
                families.append(
                    ('1^a0^b2^c1', [1] * a + [0] * b + [2] * c + [1], a, b, c)
                )
    for family, lab, a, b, c in families:
        sig = tuple(lab)
        if sig in seen:
            continue
        seen.add(sig)
        checked += 1
        v = attempt(lab)
        if v:
            item = dict(
                family=family, a=a, b=b, c=c, source=lab, target=v, counts=row(lab)[:2]
            )
            out.append(item)
    require(checked == 7168 and (not out), 'complete stated suffix failure')
