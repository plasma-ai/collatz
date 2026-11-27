"""Exact finite block closures. A state or height cap returns no verdict."""

from fractions import Fraction as F
import json, sys, itertools


def step(A, B, e):
    d = (e + B.numerator) % 2
    A2 = A * 3 if (d, e) == (1, 0) else A / 3 if (d, e) == (0, 1) else A
    B2 = (3**d * B + d - A2 * e) / 2
    return (A2, B2, d)


def block(state, dd):
    A, B = state
    out = []
    for e in map(int, dd):
        A, B, d = step(A, B, e)
        out.append(d)
    return ((A, B), tuple(out))


def closure(start, S, cap_states=400, cap_height=10**9):
    seen = {start: None}
    frontier = [start]
    edges = []
    while frontier:
        nxt = []
        for st in frontier:
            for dd in S:
                ns, w = block(st, dd)
                if (
                    max(
                        abs(ns[0].numerator),
                        abs(ns[1].numerator),
                        ns[0].denominator,
                        ns[1].denominator,
                    )
                    > cap_height
                ):
                    return None
                edges.append((st, dd, ns, w))
                if ns not in seen:
                    seen[ns] = st
                    nxt.append(ns)
                    if len(seen) > cap_states:
                        return None
        frontier = nxt
    return (seen, edges)
