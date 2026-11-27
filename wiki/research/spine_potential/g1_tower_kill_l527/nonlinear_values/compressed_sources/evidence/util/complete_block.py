"""Paid signed combinations before and after a complete shallow segment."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
from .probe import bits, image, norm, poly, w


def scale(P, c):
    return {i: a * c for i, a in P.items() if a * c}


def candidates(bl, centers, mmax):
    out = []
    for r in centers:
        for m in range(1, min(r, mmax) + 1):
            c = bl[r + 1][0] - bl[r][0]
            if c < 1 or w.window_ok(bl, r, m, c) is None:
                break
            o, A, B = w.certificate(bl, r, m, c, verify_identity=False)
            L = o['L']
            a, b = image(A, L), image(B, L)
            if a * b <= 0:
                continue
            g = gcd(a, b)
            U = norm(A, L) + norm(B, L)
            out.append(
                dict(
                    A=A,
                    B=B,
                    L=L,
                    T=o['T_claim'],
                    r=r,
                    m=m,
                    c=c,
                    gain=Q(2 ** (o['T_claim'] - w.v2(g)) * g, U),
                )
            )
    out.sort(key=lambda z: z['gain'], reverse=True)
    return out


def examine(label, bl, left_centers, right_centers, mmax=8):
    left = candidates(bl, left_centers, mmax)[:12]
    right = candidates(bl, right_centers, mmax)[:12]
    terms, G = w.series_terms(bl)
    P = terms[-1][1] + G[-1]
    fmod = w.two_adic_value_mod(poly(bl), P)
    mod = 2**P
    best = None
    tested = 0
    rootfree = 0
    unchanged = 0
    olddirections = set()
    for v in left + right:
        a, b = image(v['A'], v['L']), image(v['B'], v['L'])
        g = gcd(a, b)
        olddirections.add((abs(a) // g, (b if a > 0 else -b) // g))
    for x in left:
        for y in right:
            slopes = {
                (a, b) for a in range(1, 5) for b in range(-4, 0) if gcd(a, b) == 1
            }
            h = max(x['T'], y['T'])
            slopes.add((2 ** (h - x['T']), -(2 ** (h - y['T']))))
            for alpha, beta in slopes:
                A = w.padd(scale(x['A'], alpha), scale(y['A'], beta))
                B = w.padd(scale(x['B'], alpha), scale(y['B'], beta))
                if not A or not B:
                    continue
                tested += 1
                L = max(max(A), max(B))
                a, b = image(A, L), image(B, L)
                if a * b <= 0:
                    continue
                rootfree += 1
                z = (a * fmod - b) % mod
                if not z:
                    continue
                T = w.v2(z)
                g = gcd(a, b)
                U = norm(A, L) + norm(B, L)
                gain = Q(2 ** (T - w.v2(g)) * g, U)
                direction = (abs(a) // g, (b if a > 0 else -b) // g)
                if direction in olddirections:
                    unchanged += 1
                if best is None or gain > best[0]:
                    best = (
                        gain,
                        dict(
                            left=[x[k] for k in ('r', 'm', 'c')],
                            right=[y[k] for k in ('r', 'm', 'c')],
                            slopes=[str(alpha), str(beta)],
                            gain_bits=bits(gain),
                            T=T,
                            L=L,
                            content=g,
                            new_direction=direction not in olddirections,
                        ),
                    )
    out = dict(
        label=label,
        left_count=len(left),
        right_count=len(right),
        tested=tested,
        rootfree=rootfree,
        unchanged=unchanged,
        best_left=bits(left[0]['gain']) if left else None,
        best_right=bits(right[0]['gain']) if right else None,
        best_glue=best[1] if best else None,
    )
    print(json.dumps(out), flush=True)
    return out


def main():
    out = []
    for h in (0, 3, 6, 12, 24):
        l = [(j + 2, 1) for j in range(24)]
        filler = [(1, 1)] * h
        right = [(j + 30, 1) for j in range(30)]
        bl = l + filler + right
        out.append(
            examine(
                'AP-separated-h=' + str(h),
                bl,
                range(8, 20),
                range(24 + h + 5, 24 + h + 20),
            )
        )
    for label in ('linear-H1', 'critical-H1'):
        for n in (6, 10, 16):
            bl = []
            ends = []
            for s in range(1, n + 4):
                bl.append((4 * s, 1))
                h = (
                    2 * s
                    if label == 'linear-H1'
                    else 3 * s - isqrt(s) - (isqrt(s) ** 2 < s)
                )
                bl.extend([(1, 1)] * h)
                ends.append(len(bl) - 1)
            out.append(
                examine(
                    label + '-through-' + str(n),
                    bl,
                    ends[max(0, n - 5) : n - 2],
                    ends[n - 2 : n],
                    mmax=1,
                )
            )
    (HERE / 'complete_block.json').write_text(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
