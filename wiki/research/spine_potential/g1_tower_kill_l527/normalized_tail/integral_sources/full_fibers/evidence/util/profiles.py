"""Profiles: exact finite evidence helpers."""

from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'escape_costs/evidence/util'))
from checks import require
from full_fiber import compute


def depth(kind, j):
    if kind == 'slow_thue':
        return 1 + (j + 2) // 3 + j.bit_count() % 2
    if kind == 'plateau':
        from math import isqrt

        return 1 + isqrt(2 * j)
    if kind == 'shallow':
        return 1 if j % 2 else 1 + j // 2 + (j // 2).bit_count() % 2
    if kind == 'bounded_gaps':
        return 1 + j + j.bit_count() % 2
    raise ValueError(kind)


def gap(kind, j):
    return 1 + j.bit_count() % 2 if kind == 'bounded_gaps' else 1


def literal(kind, anchor, count):
    o = sum((depth(kind, j) for j in range(anchor)))
    e = sum((gap(kind, j) for j in range(anchor)))
    d = depth(kind, anchor)
    F = [0] * (o + 1)
    p = G = 0
    for j in range(anchor):
        p += depth(kind, j)
        F[p] = (2 ** gap(kind, j) - 1) * 2**G
        G += gap(kind, j)
    require(p == o and G == e, 'profiles: exact obligation 31')
    c = [0] * count
    p = G = 0
    j = anchor
    while p < count:
        c[p] = (2 ** gap(kind, j) - 1) * 2**G
        G += gap(kind, j)
        j += 1
        p += depth(kind, j)
    full = [0] * (o + d + count)
    p = G = 0
    j = 0
    while True:
        p += depth(kind, j)
        if p >= len(full):
            break
        full[p] = (2 ** gap(kind, j) - 1) * 2**G
        G += gap(kind, j)
        j += 1
    expected = F + [0] * (len(full) - len(F))
    for j, a in enumerate(c):
        expected[o + d + j] += 2**e * a
    require(full == expected, 'profiles: exact obligation 49')
    return (c, (o, e, d, F, None), 1)
