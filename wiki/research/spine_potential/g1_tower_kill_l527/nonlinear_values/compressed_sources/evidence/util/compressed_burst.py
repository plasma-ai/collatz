"""Two-phase Gaussian annihilation after exact shallow-block compression.

The actual reset tape has runs D_s=a*s+d followed by h_s=b*s+h
copies of (1,1), with s starting at zero. Every run has one even step.
No value of an independent phase is assumed rational.
"""

from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
from .probe import bits, ck, image, profile, shift, val, w


def scaled_shift(P, k, c=1):
    return {i + k: v * c for i, v in P.items() if v * c}


def make(r, m, a=4, b=2, d=4, h=2):
    ck(r >= 2 * m and m >= 1 and a > 0 and b > 0, 'parameter range')
    c = a + b
    v = d + h
    nu = a + 2 * b
    eta = d + 2 * h + 1
    # P(t)=product_i (1-Q^(r+i)t)(1-x^a Q^(r+i)t).
    P = [{0: 1}]
    for i in range(1, m + 1):
        for extra in (0, a):
            e = c * (r + i) + extra
            coeff = -(2 ** (b * (r + i)))
            PP = [{} for _ in range(len(P) + 1)]
            for j, pj in enumerate(P):
                PP[j] = w.padd(PP[j], pj)
                PP[j + 1] = w.padd(PP[j + 1], scaled_shift(pj, e, coeff))
            P = PP
    aa = []
    for j, pj in enumerate(P):
        denexp = b * j * (j + 1) // 2
        numexp = (h + 1) * j
        delta = v * j - c * j * (j + 1) // 2
        row = {}
        for e, t in pj.items():
            q = Q(t * 2**numexp, 2**denexp)
            ck(
                q.denominator == 1 and e + delta >= 0,
                'literal integer polynomial coefficient',
            )
            row[e + delta] = int(q)
        aa.append(row)
    A = {}
    B1 = {}
    B2 = {}
    for j, aj in enumerate(aa):
        A = w.padd(A, aj)
        for n in range(r - j + 1):
            E = c * n * (n - 1) // 2 + v * n
            C = 2 ** (b * n * (n - 1) // 2 + (h + 1) * n)
            B1 = w.padd(B1, scaled_shift(aj, E, C))
            B2 = w.padd(B2, scaled_shift(aj, E + a * n, C))
    AA = w.padd(A, shift(A, 1), -2)
    BB = w.padd(w.padd(A, shift(A, 1), -1), shift(B2, d))
    BB = w.padd(BB, shift(B1, 1), -1)
    L = c * (r * (r - 1) // 2 + m * m + m) + v * r + a * (r - m) + d
    T = (
        nu * (r * (r + 1) // 2 + r * m - m * (m + 1) // 2)
        + eta * (r + m + 1)
        + a * m
        + 1
    )
    ck(max(max(AA), max(BB)) == L, 'exact cleared degree')
    # Check every vanished formal cell coefficient, both phases separately.
    for n in range(r + 1, r + m + 1):
        for extra in (0, a):
            residual = {}
            for j, aj in enumerate(aa):
                k = n - j
                if k < 0:
                    continue
                E = c * k * (k - 1) // 2 + v * k + extra * k
                C = 2 ** (b * k * (k - 1) // 2 + (h + 1) * k)
                residual = w.padd(residual, scaled_shift(aj, E, C))
            ck(not residual, 'two actual phases vanish on the whole chosen window')
    return dict(r=r, m=m, a=a, b=b, d=d, h=h, L=L, T=T), AA, BB, A


def blocks(cells, a=4, b=2, d=4, h=2):
    tape = []
    for s in range(cells):
        tape.append((a * s + d, 1))
        tape.extend([(1, 1)] * (b * s + h))
    return tape


def main():
    rows = []
    for k in range(1, 7):
        o, A, B, A0 = make(4 * k, k)
        bl = blocks(7 * k + 8)
        prof, gain = profile(A, B, bl)
        ck(prof['order'] == o['T'], 'direct original-tape residual order')
        ck(
            o['L'] == 54 * k * k + 30 * k + 4 and o['T'] == 92 * k * k + 61 * k + 10,
            'closed degree/order',
        )
        ck(image(A, o['L']) * image(B, o['L']) > 0, 'positive-bank root guard')
        row = o | prof
        row['gain_without_content_bits'] = bits(Q(2 ** o['T'], prof['U']))
        row['a_image'] = image(A, o['L'])
        row['b_image'] = image(B, o['L'])
        row['delta_norm'] = str(val({i: abs(t) for i, t in A0.items()}) - 1)
        rows.append(row)
        print(
            json.dumps(
                {
                    k: row[k]
                    for k in (
                        'r',
                        'm',
                        'L',
                        'T',
                        'content',
                        'gain_bits',
                        'gain_without_content_bits',
                        'A_positive',
                        'B_positive',
                    )
                }
            ),
            flush=True,
        )
    # Opposite-sign and multiplier-five controls, using the actual new sources.
    controls = []
    for p in (3, 5):
        o, A, B, _ = make(8, 2)
        prof, gain = profile(A, B, blocks(24), p=p)
        controls.append(
            dict(p=p, profile=prof, a=image(A, o['L'], p), b=image(B, o['L'], p))
        )
    (HERE / 'compressed_burst.json').write_text(
        json.dumps(dict(rows=rows, controls=controls), indent=2)
    )


if __name__ == '__main__':
    main()
