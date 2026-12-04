"""The exact finite changing-offset graph and its scoped closed-path tests."""

import itertools
from fractions import Fraction as F

from .checks import require
from .constructors import decode
from .words import affine, numerator

U = "1101" * 3
A = 3**9
C = numerator(U)
LOW = 1115


def edge(b, bp, e):
    Q = 2 ** (12 + e)
    S = F(59 * C + Q * bp - A * b, 32)
    if S.denominator != 1 or S <= 0:
        return None
    v = decode(int(S), 12 + e, 9)
    if v is None:
        return None
    if 59 * LOW + b <= 0 or 59 * LOW + bp <= 0:
        return None
    cap_a = F(6561, 1024)
    cap_b = F(10181, 1024)
    if e <= 2:
        cap_a, cap_b = (cap_a * F(A, Q), cap_a * F(C, Q) + cap_b)
    _, _, ph = affine(v)
    for a, c in ph:
        da = cap_a - a * F(59, 32)
        db = cap_b - a * F(b, 32) - c
        if da < 0 or da * LOW + db <= 0:
            return None
    return v


def invariant(states, edges, labels):
    kept = set(states)
    while True:
        new = {
            b
            for b in kept
            if all(
                (any((x == b and y in kept for x, y, _ in edges[e])) for e in labels)
            )
        }
        if new == kept:
            return sorted(kept)
        kept = new


def closed_walk(states, edges, labels):
    for start in states:
        paths = {start: []}
        for e in labels:
            nxt = {}
            for b, bp, v in edges[e]:
                if b in paths and bp not in nxt:
                    nxt[bp] = paths[b] + [(b, bp, e, v)]
            paths = nxt
        if start in paths:
            return paths[start]
    return None


def check():
    states = [39 + 32 * j for j in range(-8, 9)]
    edges = {e: [] for e in range(9)}
    for e in edges:
        for b, bp in itertools.product(states, repeat=2):
            v = edge(b, bp, e)
            if v is not None:
                edges[e].append((b, bp, v))
    require(not edges[1] and (not edges[4]), "not edges[1] and (not edges[4])")
    require(
        invariant(states, edges, (0, 2, 3)) == [39],
        "invariant(states, edges, (0, 2, 3)) == [39]",
    )
    for labels in ((0, 1, 2, 3), (2, 3, 4), (0, 1, 2, 3, 4, 5)):
        require(
            not invariant(states, edges, labels), "not invariant(states, edges, labels)"
        )
    for labels in ((1, 3, 3), (4,), (2, 4), (1, 4)):
        require(
            closed_walk(states, edges, labels) is None,
            "closed_walk(states, edges, labels) is None",
        )
    require(
        closed_walk(states, edges, (2, 3)) is not None,
        "closed_walk(states, edges, (2, 3)) is not None",
    )
    pass
    for labels in ((0, 2, 3), (0, 1, 2, 3), (2, 3, 4), (0, 1, 2, 3, 4, 5)):
        pass
    for labels in ((1, 3, 3), (4,), (2, 4), (2, 3), (1, 4), (0, 3, 3, 3, 3)):
        pass
