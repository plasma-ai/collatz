"""First test of weighted residual absorption using one original prefix.

For a fixed Gaussian A, retain in B precisely the monomials of A*f whose
individual dyadic weights are below a moving threshold. Evaluate the exact
remaining rational sum; bound every omitted word term. Pay all coefficients,
denominators and image content. This is a restricted affine family, not an
optimization over all source auxiliaries. Small deterministic probes only.
"""

from __future__ import annotations

import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
from .probe import bits, ck, image, norm, poly, w


def best(A, blocks, cap, p=3):
    P = w.pmul(A, poly(blocks))
    terms, G = w.series_terms(blocks)
    tail = terms[-1][1] + G[-1]
    H = max(max(P), max(A))
    weights = sorted((i + w.v2(a), i, a) for i, a in P.items())
    pow3 = [p**j for j in range(H + 1)]
    cleared = {i: a * 2**i * pow3[H - i] for i, a in P.items()}
    residual = sum(cleared.values())
    bv = 0
    U = norm(A, H, p)
    av = image(A, H, p)
    L = max(A)
    bestrow = None
    k = 0
    while k < len(weights):
        weight = weights[k][0]
        if weight >= cap:
            break
        while k < len(weights) and weights[k][0] == weight:
            _, i, a = weights[k]
            v = cleared[i]
            residual -= v
            bv += v
            U += abs(v)
            L = max(L, i)
            k += 1
        T = min(w.v2(residual), tail)
        if tail <= T or bv <= 0 or av <= 0:
            continue
        scale = pow3[H - L]
        ck(av % scale == bv % scale == U % scale == 0, 'exact degree descent')
        aa, bb, uu = av // scale, bv // scale, U // scale
        g = gcd(aa, bb)
        ck(w.v2(g) <= T, 'primitive order nonnegative')
        gain = Q(2 ** (T - w.v2(g)) * g, uu)
        if bestrow is None or gain > bestrow[0]:
            bestrow = (
                gain,
                dict(
                    L=L,
                    order=T,
                    threshold=weight + 1,
                    gain_bits=bits(gain),
                    content=g,
                    U=uu,
                ),
            )
    return bestrow[1] if bestrow else None


def main():
    rows = []
    for r, m in ((12, 7), (20, 12), (30, 18), (50, 30)):
        base = [(j + 2, 1) for j in range(2 * r + 10)]
        out, A, B = w.certificate(base, r, m, 1, verify_identity=False)
        for off in (None, -m // 2, 0, m // 2):
            bl = base.copy()
            if off is not None:
                bl[r + off] = (bl[r + off][0] + 1, 1)
            row = dict(r=r, m=m, defect=off, best=best(A, bl, out['T_claim'] + 2))
            rows.append(row)
            print(json.dumps(row), flush=True)
        # Feed an unrelated strict-TM prefix to the same weighted absorption,
        # choosing the nominal c=1 or c=2 Gaussian A around its true central depth.
        d = 2
        bl = []
        for j in range(2 * r + 10):
            bl.append((d, 1))
            d += 1 + (j.bit_count() % 2)
        for c in (1, 2):
            dr = bl[r][0]
            aa = {}
            for k in range(m + 1):
                aa = w.padd(
                    aa,
                    {
                        e + dr * k: (-1) ** k * 2**k * v
                        for e, v in w.gauss_binom(m, k, c).items()
                    },
                )
            row = dict(r=r, m=m, tm_step=c, best=best(aa, bl, out['T_claim'] + r * r))
            rows.append(row)
            print(json.dumps(row), flush=True)
    (HERE / 'adaptive.json').write_text(json.dumps(rows, indent=2))
