"""First signed-sum repair after the positive-product failure.

Combine actual window source pairs before evaluating, keeping the literal norm.
Small rational slopes and dyadically aligned slopes are searched; all original
prefix denominators and complete image content are charged. Root-freeness is
checked by exact signs of the resulting affine evaluation.
"""

from __future__ import annotations

import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
from .probe import bits, ck, image, norm, poly, w


def scale(A, c):
    return {j: c * a for j, a in A.items() if c * a}


def case(label, blocks, centers, mmax):
    rows = []
    for r in centers:
        for c in (1, 2):
            for m in range(1, min(mmax, r) + 1):
                if w.window_ok(blocks, r, m, c) is None:
                    break
                o, A, B = w.certificate(blocks, r, m, c, verify_identity=False)
                L = o['L']
                a = image(A, L)
                b = image(B, L)
                if a * b <= 0:
                    continue
                g = gcd(a, b)
                U = norm(A, L) + norm(B, L)
                gain = Q(2 ** (o['T_claim'] - w.v2(g)) * g, U)
                rows.append(
                    dict(r=r, m=m, c=c, A=A, B=B, T=o['T_claim'], L=L, gain=gain)
                )
    rows.sort(key=lambda z: z['gain'], reverse=True)
    # Include best windows plus a range of centers to retain both sides of a defect.
    chosen = rows[:14]
    for r in centers:
        at = [z for z in rows if z['r'] == r]
        if at and all(z is not at[0] for z in chosen):
            chosen.append(at[0])
    best = None
    tested = 0
    rootfree = 0
    terms, G = w.series_terms(blocks)
    precision = terms[-1][1] + G[-1]
    fmod = w.two_adic_value_mod(poly(blocks), precision)
    mod = 2**precision
    for ii, left in enumerate(chosen):
        for right in chosen[ii + 1 :]:
            slopes = {(a, b) for a in (1, 2, 3) for b in (-1, -2, -3) if gcd(a, b) == 1}
            h = max(left['T'], right['T'])
            slopes.add((2 ** (h - left['T']), -(2 ** (h - right['T']))))
            for aa, bb in slopes:
                A = w.padd(scale(left['A'], aa), scale(right['A'], bb))
                B = w.padd(scale(left['B'], aa), scale(right['B'], bb))
                if not A or not B:
                    continue
                L = max(max(A), max(B))
                a = image(A, L)
                b = image(B, L)
                tested += 1
                if a * b <= 0:
                    continue
                rootfree += 1
                v = ((a % mod) * fmod - b) % mod
                if v == 0:
                    continue
                T = w.v2(v)
                g = gcd(a, b)
                ck(w.v2(g) <= T, 'content order')
                U = norm(A, L) + norm(B, L)
                gain = Q(2 ** (T - w.v2(g)) * g, U)
                if best is None or gain > best[0]:
                    best = (
                        gain,
                        dict(
                            left=[left[k] for k in ('r', 'm', 'c')],
                            right=[right[k] for k in ('r', 'm', 'c')],
                            slopes=[str(aa), str(bb)],
                            L=L,
                            T=T,
                            content=g,
                            gain_bits=bits(gain),
                        ),
                    )
    result = dict(
        label=label,
        candidates=len(rows),
        selected=len(chosen),
        tested=tested,
        rootfree=rootfree,
        best_single_bits=bits(rows[0]['gain']),
        best_glue=best[1] if best else None,
    )
    print(json.dumps(result), flush=True)
    return result


def main():
    out = []
    for r, m in ((12, 7), (20, 12), (30, 18)):
        bl = [(j + 2, 1) for j in range(2 * r + 12)]
        bl[r] = (bl[r][0] + 1, 1)
        out.append(case('one defect r=' + str(r), bl, range(r - m + 1, r + m), m))
    d = 2
    bl = []
    for j in range(85):
        bl.append((d, 1))
        d += 1 + j.bit_count() % 2
    out.append(case('strict TM centers 15..30', bl, range(15, 31), 2))
    (HERE / 'signed_glue.json').write_text(json.dumps(out, indent=2))
