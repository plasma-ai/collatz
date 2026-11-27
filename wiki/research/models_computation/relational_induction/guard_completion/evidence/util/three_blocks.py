"""Exact full-guard three-even-block attempt, with proved anchor pruning.

P=O^a E^d O^b E^e O^c E^f joins O^i(W-1).  All exponents positive.
There is no beam, numerical pruning, or larger-depth ternary refinement.
The full-carry L8252 bounds are g=287, E=171, i<=460.
"""
from .check import require, WORDS

import json
import sys
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
from .common import A, D, CQ, price_parameters, valuation as v3

def full_price_parameters():
    g, ys, kappa, eta, w0, bound = price_parameters()
    return (kappa, eta, w0, g, bound)

def run(emax=171, collect=False):
    kappa, eta, w0, g, bound = full_price_parameters()
    require(3 <= emax <= bound, 'three_blocks.py: 3 <= emax <= bound')
    jmax = 460
    p2 = [2 ** j for j in range(1200)]
    p3 = [3 ** j for j in range(1200)]
    w3 = 47 * pow(2 ** 168, -1, 9) % 9
    ys = (A ** 5 * 3 ** 105 * w3 + CQ) * pow(D ** 5, -1, p3[g]) % p3[g]
    y = ys - 5
    bases = [p3[i] * y for i in range(jmax + 1)]
    best = None
    payers = []
    counts = [0, 0, 0]
    admissible = 0
    candidate_rows = set() if collect else None
    margins = {}
    start = monotonic()

    def inspect(i, f, c, e, b, d, q2, case):
        nonlocal best, admissible
        counts[case] += 1
        require(q2 % p3[b] == 0, 'three_blocks.py: q2 % p3[b] == 0')
        z2 = p2[b] * (q2 // p3[b]) - p2[i]
        q3 = p2[d] * z2 + p2[i]
        a = min(v3(q3), g + i - c - b)
        excess = a + b + c - i
        if a < 1 or excess <= 0:
            return
        admissible += 1
        evens = d + e + f
        key = (evens, excess)
        if key not in margins:
            alpha = F(p2[evens + excess], p3[excess])
            margin = (alpha - kappa) * w0 - p2[evens] - eta
            margins[key] = (alpha, margin)
        alpha, margin = margins[key]
        row = (i, a, d, b, e, c, f)
        if collect:
            candidate_rows.add(row)
        if best is None or alpha < best[0]:
            best = (alpha, row)
        if alpha <= kappa or margin <= 0:
            payers.append(dict(row=row, alpha=str(alpha), lower_margin=str(margin)))

    def after_two(i, f, c, e, case):
        q1 = p2[f] * bases[i] + (1 - p2[f]) * p2[i]
        require(q1 % p3[c] == 0, 'three_blocks.py: q1 % p3[c] == 0')
        z1 = p2[c] * (q1 // p3[c]) - p2[i]
        q2 = p2[e] * z1 + p2[i]
        bmax = min(v3(q2), g + i - c)
        for b in range(1, bmax + 1):
            for d in range(1, emax - e - f + 1):
                inspect(i, f, c, e, b, d, q2, case)
    for f in range(1, emax - 1):
        kf = v3(p2[f] - 1)
        for i in range(kf + 1):
            q1 = p2[f] * bases[i] + (1 - p2[f]) * p2[i]
            cmax = min(v3(q1), g + i)
            for c in range(1, cmax + 1):
                for e in range(1, emax - f):
                    after_two(i, f, c, e, 0)
        for c in range(1, kf + 1):
            anchor1 = p2[c] * ((1 - p2[f]) // p3[c]) - 1
            for e in range(1, emax - f):
                k2 = v3(p2[e] * anchor1 + 1)
                for i in range(kf + 1, min(jmax, c + k2) + 1):
                    after_two(i, f, c, e, 1)
                for b in range(1, k2 + 1):
                    anchor2 = p2[b] * ((p2[e] * anchor1 + 1) // p3[b]) - 1
                    for d in range(1, emax - e - f + 1):
                        k3 = v3(p2[d] * anchor2 + 1)
                        lo = max(kf + 1, c + k2 + 1)
                        hi = min(jmax, c + b + k3)
                        for i in range(lo, hi + 1):
                            q1 = p2[f] * bases[i] + (1 - p2[f]) * p2[i]
                            z1 = p2[c] * (q1 // p3[c]) - p2[i]
                            q2 = p2[e] * z1 + p2[i]
                            inspect(i, f, c, e, b, d, q2, 2)
    result = dict(emax=emax, g=g, jmax=jmax, counts=counts, admissible=admissible, best=dict(alpha=str(best[0]), row=best[1]) if best else None, possible_payers=payers, seconds=round(monotonic() - start, 3))
    if emax == 171:
        require(not payers, 'three_blocks.py: not payers')
        require(counts == [649172, 416657, 85585] and admissible == 347516, 'three_blocks.py: counts == [649172, 416657, 85585] and admissible == 347516')
        require(best == (F(8192, 2187), (1, 1, 1, 4, 1, 3, 4)), 'three_blocks.py: best == (F(8192, 2187), (1, 1, 1, 4, 1, 3, 4))')
    return (result, candidate_rows)

def calibrate(emax):
    """Compare every eligible tuple to an unpruned finite-box traversal."""
    result, pruned = run(emax, collect=True)
    kappa, eta, w0, g, bound = full_price_parameters()
    ys = (A ** 5 * 3 ** 105 * (47 * pow(2 ** 168, -1, 9) % 9) + CQ) * pow(D ** 5, -1, 3 ** g) % 3 ** g
    full = set()
    for i in range(461):
        p2i = 2 ** i
        for f in range(1, emax - 1):
            q1 = 2 ** f * 3 ** i * (ys - 5) + (1 - 2 ** f) * p2i
            for c in range(1, min(v3(q1), g + i) + 1):
                z1 = 2 ** c * (q1 // 3 ** c) - p2i
                for e in range(1, emax - f):
                    q2 = 2 ** e * z1 + p2i
                    for b in range(1, min(v3(q2), g + i - c) + 1):
                        z2 = 2 ** b * (q2 // 3 ** b) - p2i
                        for d in range(1, emax - f - e + 1):
                            a = min(v3(2 ** d * z2 + p2i), g + i - c - b)
                            if a >= 1 and a + b + c > i:
                                full.add((i, a, d, b, e, c, f))
    require(full == pruned, 'three_blocks.py: full == pruned')
    out = dict(emax=emax, i_max=460, eligible_rows=len(full), exact_tuple_sets_agree=True)
