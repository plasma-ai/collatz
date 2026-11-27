"""Exact odd and even denominator palette, preserving both source guards."""

from math import gcd, lcm
from util.native import native_words, source, replay

P, Q, A, R = 243, 128, 106, 115
WORDS = native_words(1)
GUARD = (18, 87)


def factor2(v):
    tw = 1
    while v % 2 == 0:
        v //= 2
        tw *= 2
    return tw, v


def graph(u, v):
    tw, odd = factor2(v)
    if not (tw <= 128 and gcd(u, v) == 1):
        raise ArithmeticError(
            'Certificate obligation failed: tw <= 128 and gcd(u, v) == 1'
        )
    lo = -(-(106 * u - 844 * v) // R)
    hi = (107 * u - 211 * v) // R
    edges = {}
    for e in range(lo, hi + 1):
        for ep in (0, 1):
            if (e + u * GUARD[ep]) % tw:
                continue
            row = {}
            for b in WORDS:
                z = P * e + v * b - u * (A + ep)
                if z % Q:
                    continue
                nxt = z // Q
                if not lo <= nxt <= hi:
                    continue
                for ep1 in (0, 1):
                    if (nxt + u * GUARD[ep1]) % tw == 0:
                        if not (ep1 not in row):
                            raise ArithmeticError(
                                'Certificate obligation failed: ep1 not in row'
                            )
                        row[ep1] = (nxt, ep1, b)
            edges[e, ep] = row
    return odd, edges


def certify():
    pairs = {(u, v) for v in range(1, 33) for u in range(1, 17 * v) if gcd(u, v) == 1}
    for v in (81, 243, 729):
        for k in (17, 26, 32, 36):
            u = k * 128
            d = gcd(u, v)
            if u < 17 * v:
                pairs.add((u // d, v // d))
    pairs = sorted(pairs, key=lambda z: (z[1], z[0]))
    modulus = lcm(*(factor2(v)[1] for u, v in pairs))
    edges = {}
    initial = {0: set(), 1: set()}
    details = {}
    for i, (u, v) in enumerate(pairs):
        odd, ee = graph(u, v)
        for (e, ep), row in ee.items():
            edges[i, e, ep] = {n: (i, z[0], z[1]) for n, z in row.items()}
            details[i, e, ep] = {n: z[2] for n, z in row.items()}
            if e % odd == 0:
                initial[ep].add((i, e, ep))
    layer = {frozenset(initial[ep]): str(ep) for ep in (0, 1)}
    counts = []
    word = None
    for depth in range(1, 20):
        counts.append(
            dict(
                prefix_length=depth,
                frontier=len(layer),
                minimum_candidates=min(map(len, layer)),
            )
        )
        if frozenset() in layer:
            word = layer[frozenset()]
            break
        nxt = {}
        for ss, prefix in layer.items():
            for ep in (0, 1):
                ns = frozenset(edges[s][ep] for s in ss if ep in edges[s])
                nxt.setdefault(ns, prefix + str(ep))
        layer = nxt
        if not (len(layer) < 200000):
            raise ArithmeticError('Certificate obligation failed: len(layer) < 200000')
    if not (word is not None):
        raise ArithmeticError('Certificate obligation failed: word is not None')
    bits = tuple(map(int, word))
    qm = Q ** len(bits)
    g = source(bits)
    g += qm * ((-g) * pow(qm, -1, modulus) % modulus)
    if not (g % modulus == 0):
        raise ArithmeticError('Certificate obligation failed: g % modulus == 0')
    checked = 0
    # Directly replay every initial integral output through the known prefix,
    # stopping at the first failed bounded-carry or five-odd native block.
    for i, e, ep in initial[bits[0]]:
        u, v = pairs[i]
        if not ((u * g + e) % v == 0):
            raise ArithmeticError('Certificate obligation failed: (u * g + e) % v == 0')
        y = (u * g + e) // v
        gg = g
        ee = e
        failed = False
        for ep, ep1 in zip(bits, bits[1:]):
            state = (i, ee, ep)
            if ep1 not in edges[state]:
                failed = True
                break
            ee1 = edges[state][ep1][1]
            b = details[state][ep1]
            for bit in WORDS[b]:
                if not (y % 2 == int(bit)):
                    raise ArithmeticError(
                        'Certificate obligation failed: y % 2 == int(bit)'
                    )
                y = (3 * y + 1) // 2 if y % 2 else y // 2
            gg = (P * gg + A + ep) // Q
            if not (v * y - u * gg == ee1):
                raise ArithmeticError(
                    'Certificate obligation failed: v * y - u * gg == ee1'
                )
            ee = ee1
        if not (failed):
            raise ArithmeticError('Certificate obligation failed: failed')
        checked += 1
    out = dict(
        pairs=len(pairs),
        all_denominators_up_to=32,
        odd_modulus=str(modulus),
        prefix=word,
        original_g=str(g),
        original_x=str(36 * g + 31),
        direct_candidate_replays=checked,
        counts=counts,
        tested_pairs=pairs,
        native_replay=replay(bits, 36, 31, 1, original_g=g),
    )
    return out
