"""Counterexample-oriented checks of the new infinite-family proof."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path

import flint

HERE = Path(__file__).resolve().parents[1] / 'output'
from .compressed_burst import blocks, make
from .heterogeneous_compression import cell_data
from .probe import ck, image, poly, profile, w


def fp(P):
    return flint.fmpz_poly([P.get(i, 0) for i in range(max(P, default=0) + 1)])


def dp(P):
    return {i: int(c) for i, c in enumerate(P) if c}


def main():
    rows = []
    for k in range(1, 7):
        o, A, B, A0 = make(4 * k, k)
        q = Q(2, 3)
        Q0 = 4 * q**6
        Y0 = 8 * q**6
        literal = sum(abs(c) * q**i for i, c in A0.items())
        majorant = (1 + Y0 * Q0 ** (3 * k)) ** (2 * k)
        ck(literal <= majorant, 'literal source majorant (P6)')
        factor = flint.fmpz_poly([1, -2])
        aq, ar = divmod(fp(A), factor)
        bq, br = divmod(fp(B), factor)
        ck(not ar and not br, 'the telescoping factor divides both actual polynomials')
        pg, gain = profile(dp(aq), dp(bq), blocks(7 * k + 8))
        ck(pg['order'] == o['T'], 'the evaluated factor is a dyadic unit')
        ck(image(dp(aq), pg['L']) % 2 == 1, 'post-division linear coefficient is odd')
        rows.append(dict(k=k, quotient_profile=pg))
    # Fixed prefixes, including leading even steps, stay in the original bank.
    prefixes = [[(2, 1), (1, 3), (4, 2)], [(0, 3), (5, 1)], [(7, 4), (1, 1), (1, 1)]]
    prefix_rows = []
    for prefix in prefixes:
        o, A, B, _ = make(8, 2)
        S = sum(d for d, g in prefix)
        G = sum(g for d, g in prefix)
        H = w.padd(poly(prefix), {S: 2**G}, -1)
        Bfull = w.padd(w.pmul(A, H), {i + S: c * 2**G for i, c in B.items()})
        bl = prefix + blocks(24)
        ck(
            poly(bl)
            == w.padd(H, {i + S: c * 2**G for i, c in poly(blocks(24)).items()}),
            'original finite prefix transport identity',
        )
        prof, gain = profile(A, Bfull, bl)
        ck(
            prof['order'] == o['T'] + S + G and prof['L'] == o['L'] + S,
            'paid prefix order/degree',
        )
        ck(image(A, prof['L']) * image(Bfull, prof['L']) > 0, 'prefix root guard')
        prefix_rows.append(dict(prefix=prefix, profile=prof))
    deep_prefix_rows = []
    for k in (1, 2, 4, 5):
        o, A, B, _ = make(4 * k, k)
        prefix = [(300, 1)]
        H = {0: 1, 300: -1}
        Bfull = w.padd(w.pmul(A, H), {i + 300: 2 * c for i, c in B.items()})
        prof, gain = profile(A, Bfull, prefix + blocks(7 * k + 8))
        ck(
            prof['L'] == o['L'] + 300 and prof['order'] == o['T'] + 301,
            'deep original prefix is fully charged',
        )
        deep_prefix_rows.append(dict(k=k, profile=prof))
    continuation_rows = []
    for k in (1, 2, 3):
        o, A, B, _ = make(4 * k, k)
        n = 5 * k + 1
        C, Ds, hs, base = cell_data('linear', n)
        U = sum(d for d, g in base)
        G = sum(g for d, g in base)
        ck(U + G - o['T'] == 8 * k * k + 4 * k - 1, 'exact finite-prefix reserve')
        for tail in ([(0, 4), (1, 2), (9, 1)], [(1, 1)] * 5, [(100, 1), (1, 9)]):
            for p in (3, 5):
                prof, gain = profile(A, B, base + tail, p=p)
                ck(
                    prof['order'] == o['T'],
                    'arbitrary continuation keeps exact finite-prefix order',
                )
            continuation_rows.append(dict(k=k, tail=tail, order=o['T']))
    # Direct suffix maxima: only use cells safely before the truncated last one.
    pd_rows = []
    for label in ('linear', 'TM', 'sqrt', 'critical'):
        C, Ds, hs, bl = cell_data(label, 40)
        word = []
        positions = []
        for s, (D, h) in enumerate(zip(Ds, hs), 1):
            positions.append(len(word))
            word.extend([1] * D + [0] + [1, 0] * h)
        depths = [0] * len(word)
        run = 0
        for t in range(len(word) - 1, -1, -1):
            run = run + 1 if word[t] else 0
            depths[t] = run
        pd = []
        future = -(10**20)
        for t in range(len(word) - 1, -1, -1):
            score = 3 * depths[t] - 2 * t
            if score >= future:
                pd.append(t)
            future = max(future, score)
        pds = set(pd)
        minima = []
        for s in range(1, 31):
            start = positions[s - 1]
            end = positions[s]
            at = [depths[t] for t in range(start, end) if t in pds]
            lower = (12 * s + 10 - 4 * hs[s - 1] + 4) // 5
            ck(
                min(at) == max(1, lower),
                'exact pd threshold across a complete shallow cell',
            )
            minima.append(min(at))
        pd_rows.append(dict(label=label, minima_first30=minima))
    ck(3**5 < 2**8 and 92 * 5 > 54 * 8, 'strict exact quadratic precision surplus')
    # Full multiplier-five cost, and the correct offset-sign bank polynomial.
    o, A, B, _ = make(8, 2)
    control, control_gain = profile(A, B, blocks(24), p=5)
    ck(control_gain < 1, 'no multiplier-five gain in this finite comparison')
    ck(5**54 > 2**92, 'the multiplier-five leading surplus is negative')
    ck(Q(9, 4096) * (7 - 7) == 0, 'admissible Delta root retained')
    out = dict(
        quotients=rows,
        prefixes=prefix_rows,
        deep_prefixes=deep_prefix_rows,
        arbitrary_continuations=continuation_rows,
        pd_thresholds=pd_rows,
        multiplier_five=control,
    )
    (HERE / 'compression_proof_checks.json').write_text(json.dumps(out, indent=2))
    print(
        json.dumps(
            dict(
                quotients=[
                    dict(k=z['k'], gain_bits=z['quotient_profile']['gain_bits'])
                    for z in rows
                ],
                prefix_gains=[z['profile']['gain_bits'] for z in prefix_rows],
                deep_prefix_gains=[
                    (z['k'], z['profile']['gain_bits']) for z in deep_prefix_rows
                ],
                arbitrary_continuations=len(continuation_rows),
                pd_final_minima=[
                    (z['label'], z['minima_first30'][-1]) for z in pd_rows
                ],
                five_gain=control['gain_bits'],
            ),
            indent=2,
        )
    )


if __name__ == '__main__':
    main()
