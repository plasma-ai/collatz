"""Exact local implementation; all obligations use the shared checker."""

from fractions import Fraction as F
from .common import check


def cut(shadow, roots=(-1, -5, -7, -10), cap=1000000):
    den = shadow.denominator
    check(den & den - 1 == 0, "cuts predicate den & den - 1 == 0")
    depth = den.bit_length() - 1
    states = {(shadow.numerator, 0): ""}
    peak = 1
    for r in range(depth):
        half = 2 ** (depth - r - 1)
        nxt = {}
        for (num, k), word in states.items():
            nxt.setdefault((num, k), word + "E")
            if (num - half) % 3 == 0:
                nxt.setdefault(((num - half) // 3, k + 1), word + "O")
        states = nxt
        peak = max(peak, len(states))
        if len(states) > cap:
            return {"status": "cap", "depth": r + 1, "states": len(states)}
    hits = [
        {"root": num, "k": k, "inverse": word}
        for (num, k), word in states.items()
        if num in roots
    ]
    return {
        "status": "complete",
        "depth": depth,
        "states": len(states),
        "peak": peak,
        "hits": hits,
    }


def shadow(word):
    x = F(-7, 2)
    for ch in word:
        x = (3 * x + 1) / 2 if ch == "O" else x / 2
    return x


def target_cut(x, root, cap=200000):
    """Bounds on exact forward ranges prune the prescribed integer root."""
    depth = x.denominator.bit_length() - 1
    check(x.denominator == 2**depth, "cuts predicate x.denominator == 2 ** depth")
    mins = [root]
    maxs = [root]
    for s in range(depth):
        if s == 0:
            first = root if root % 2 else 3 * root + 1
            mins.append(first)
            maxs.append(first)
        else:
            mins.append(min(mins[-1], 3 * mins[-1] + 2**s))
            maxs.append(max(maxs[-1], 3 * maxs[-1] + 2**s))
    if not mins[depth] <= x.numerator <= maxs[depth]:
        return {"status": "complete", "hits": [], "peak": 0}
    states = {(x.numerator, 0): ""}
    peak = 1
    for r in range(depth):
        s = depth - r - 1
        half = 2**s
        nxt = {}
        for (num, k), word in states.items():
            if mins[s] <= num <= maxs[s]:
                nxt.setdefault((num, k), word + "E")
            if (num - half) % 3 == 0:
                nn = (num - half) // 3
                if mins[s] <= nn <= maxs[s]:
                    nxt.setdefault((nn, k + 1), word + "O")
        states = nxt
        peak = max(peak, len(states))
        if len(states) > cap:
            return {
                "status": "cap",
                "depth": r + 1,
                "states": len(states),
                "peak": peak,
            }
    hits = [
        {"root": num, "k": k, "inverse": word}
        for (num, k), word in states.items()
        if num == root
    ]
    return {
        "status": "complete",
        "depth": depth,
        "states": len(states),
        "peak": peak,
        "hits": hits,
    }
