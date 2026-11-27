"""Finite exact carry graphs into all seven-step/five-odd native words."""

from fractions import Fraction as F
from math import gcd
from collections import deque
from util.native import native_words, source

P, Q, A, R = 243, 128, 106, 115
WORDS = native_words(1)


def graph(u, v, all_edges=False):
    if not (gcd(u, v) == 1 and v % 2):
        raise ArithmeticError('Certificate obligation failed: gcd(u, v) == 1 and v % 2')
    lo = -(-(106 * u - 844 * v) // 115)
    hi = (107 * u - 211 * v) // 115
    # Distinct words have distinct offsets modulo q, since each word has one
    # distinct parity cylinder and the common odd multiplier p is invertible.
    lookup = {v * b % Q: b for b in WORDS}
    if not (len(lookup) == len(WORDS)):
        raise ArithmeticError(
            'Certificate obligation failed: len(lookup) == len(WORDS)'
        )
    edges = {}
    for e in range(lo, hi + 1):
        row = {}
        for ep in (0, 1):
            b = lookup.get((u * (A + ep) - P * e) % Q)
            if b is not None:
                nxt = (P * e + v * b - u * (A + ep)) // Q
                if lo <= nxt <= hi:
                    row[ep] = (nxt, b)
        edges[e] = row
    live = set(edges)
    while True:
        nxt = {e for e in live if any(t in live for t, b in edges[e].values())}
        if nxt == live:
            break
        live = nxt
    universal = set(edges)
    while True:
        nxt = {
            e
            for e in universal
            if len(edges[e]) == 2 and all(t in universal for t, b in edges[e].values())
        }
        if nxt == universal:
            break
        universal = nxt
    # Check every full-follower state on native finite lifts with its source
    # residue modulo v.  q and v are coprime, so CRT preserves the prefix.
    replay = 0
    for e in universal:
        for bits in ((0,) * 10, (1,) * 10, (0, 1) * 5, (1, 0, 0, 1, 1, 0, 1, 0, 1, 1)):
            mod = Q ** len(bits)
            g = source(bits)
            z = (-e * pow(u, -1, v) - g) * pow(mod, -1, v) % v if v > 1 else 0
            g += mod * z
            if not ((u * g + e) % v == 0):
                raise ArithmeticError(
                    'Certificate obligation failed: (u * g + e) % v == 0'
                )
            w = (u * g + e) // v
            carry = e
            for ep in bits:
                nxt, b = edges[carry][ep]
                for bit in WORDS[b]:
                    if not (w % 2 == int(bit)):
                        raise ArithmeticError(
                            'Certificate obligation failed: w % 2 == int(bit)'
                        )
                    w = (3 * w + 1) // 2 if w % 2 else w // 2
                g = (P * g + A + ep) // Q
                carry = nxt
                if not (v * w - u * g == carry):
                    raise ArithmeticError(
                        'Certificate obligation failed: v * w - u * g == carry'
                    )
            replay += 1
    return dict(
        u=u,
        v=v,
        state_count=len(edges),
        live=len(live),
        universal=sorted(universal),
        source_residues=sorted({(-e * pow(u, -1, v)) % v for e in universal})
        if v > 1
        else ([0] if universal else []),
        replay_count=replay,
        edges={
            str(e): {str(ep): [t, b] for ep, (t, b) in edges[e].items()}
            for e in (edges if all_edges else live)
        }
        if all_edges or v == 1 or universal
        else {},
    )


def certify():
    pairs = {
        (u, v) for v in range(1, 32, 2) for u in range(1, 36 * v + 1) if gcd(u, v) == 1
    }
    for v in (81, 243, 729):
        for k in (17, 26, 32, 36):
            u = k * Q
            d = gcd(u, v)
            pairs.add((u // d, v // d))
    rows = [graph(u, v) for u, v in sorted(pairs, key=lambda z: (z[1], z[0]))]
    report = dict(
        graphs=len(rows),
        states=sum(z['state_count'] for z in rows),
        universal=[r for r in rows if r['universal']],
        integer_graphs=[r for r in rows if r['v'] == 1],
        replays=sum(z['replay_count'] for z in rows),
    )
    return report
