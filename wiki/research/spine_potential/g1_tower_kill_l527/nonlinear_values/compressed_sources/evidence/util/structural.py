"""Small exact first tests for the structural repairs; no universal inference
is taken from a finite census. The general arguments are on the owning mathematical pages.
"""

from __future__ import annotations

import json
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / 'output'
from .probe import ck, profile


def matrix_mul(A, B):
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def first_tests():
    A0 = ((4, 0), (0, 2))
    A1 = ((4, 0), (4, 2))
    products = [matrix_mul(A, B) for A in (A0, A1) for B in (A0, A1)]
    ck(matrix_mul(A0, A1) != matrix_mul(A1, A0), 'branch substitutions do not commute')
    shifts = {0}
    for h in range(1, 7):
        shifts = {2 * j + b for j in shifts for b in (0, 1)}
        ck(len(shifts) == 2**h, 'all branch addresses survive as formal leaves')
    # Counterexample to the asserted rank-D cheap-sublattice consequence.
    # Coordinates u*(Z-1)+v*(Z-1)^2+w; lattice (u,v,w)=(a,b,2c).
    # Body |u|<1024, |v|<1/4, |w|<1, so X=128.
    minima = [Q(1, 1024), Q(2), Q(4)]
    covol = 2
    volume = Q(2048) * Q(1, 2) * 2
    excess = volume / (8 * covol)
    ck(
        excess == 128 and minima[0] < 1 < minima[1],
        'large excess, only one cheap direction',
    )
    ck(
        minima[0] * minima[1] * minima[2] * volume == 8 * covol,
        'Minkowski upper equality',
    )
    # Cubic exponent support for d_j=j^2+4: its third difference at spacing h.
    S = lambda n: n * (n - 1) * (2 * n - 1) // 6 + 4 * n
    for n in (0, 3, 17):
        for h in (1, 2, 5, 10):
            delta = S(n + 3 * h) - 3 * S(n + 2 * h) + 3 * S(n + h) - S(n)
            ck(delta == 2 * h**3, 'bounded-quadratic-perturbation counterexample')
    # On an AP skeleton d_j=j+4,g=1, the successor is the next pd anchor:
    # its score difference from the present anchor is 3-2(d_j+1)<0.
    for j in range(100):
        d = j + 4
        dn = d + 1
        ck(3 * (dn - d) - 2 * (d + 1) < 0, 'AP pd skeleton')
        ck(3 * dn - 2 > 0 and 3 * dn - 2 <= 5 * d, 'clearance grows, cap is respected')
    bad = [(2, 1), (3, 1), (2, 1), (100, 1), (100, 1)]
    counter, _ = profile({0: 1, 3: -2}, {0: 1, 2: 1, 3: -2}, bad)
    ck(counter['order'] == 9, 'right endpoint mutation lowers advertised order 10 to 9')
    return dict(
        branch_products=products,
        cheap_minima=[str(v) for v in minima],
        excess=str(excess),
        endpoint_mutation_order=counter['order'],
    )


def entropy_family(stages=2):
    # Fixed symbol counts; free bits choose 10 or 01. This displayed witness
    # takes a deterministic parity sequence, while every free bit may vary.
    bits = [1] * 10 + [0]
    bits *= 10
    rows = []
    choices = 0
    for i in range(stages):
        V = i + 10
        old = len(bits)
        cell = 6 * V + 2
        cells = (old + cell - 1) // cell
        for j in range(cells):
            bits += [1] * (4 * V) + [0]
            for k in range(V):
                b = choices.bit_count() % 2
                choices += 1
                bits += [b, 1 - b]
            bits += [0]
        N = len(bits)
        root = isqrt(10 * N)
        if root * root < 10 * N:
            root += 1
        D = 5 * ((max(root, 10 * V) + 4) // 5)
        m = 2 * D // 5
        ck(D * D >= 10 * N and D - m >= 6 * V, 'exact family scale')
        ck(6 * m * 2**D <= 3**D, 'delta <= 1/2 via geometric-series bound')
        ck(
            2 ** (V + 2) * Q(2, 3) ** (5 * V) <= Q(1, 2),
            'cell coefficient mass contracts',
        )
        ck(2 ** (V + 2) * Q(2, 3) ** (4 * V) <= Q(1, 2), 'cell real deposit bound')
        S = sum(bits)
        G = N - S
        L = S + m * D
        T = S + G + (2 * m + 1) * D - m * (m + 1) // 2 + 2 * m
        gamma = Q(T) - Q(8, 5) * L
        ck(gamma >= Q(N, 5) + Q(8 * D, 5), 'uniform dyadic/height margin')
        win_start = len(bits)
        for u in range(-m, m + 1):
            bits += [1] * (D + u) + [0]
        rows.append(
            dict(
                stage=i,
                V=V,
                cells=cells,
                free_bits=cells * V,
                old_length=old,
                prefix_length=N,
                D=D,
                m=m,
                L=L,
                T=T,
                gamma_lower=str(gamma),
                end=len(bits),
                window_start=win_start,
            )
        )
    # A next deep anchor suffices for every small-depth time in the last stage.
    bits += [1] * (4 * (stages + 10)) + [0]
    depth = [0] * len(bits)
    run = 0
    for k in range(len(bits) - 1, -1, -1):
        run = run + 1 if bits[k] else 0
        depth[k] = run
    best = -(10**30)
    pd = []
    for k in range(len(bits) - 1, -1, -1):
        score = 3 * depth[k] - 2 * k
        if score >= best:
            pd.append(k)
        best = max(best, score)
    for row in rows:
        lo = row['old_length']
        hi = row['end']
        V = row['V']
        bad = [k for k in pd if lo <= k < hi and depth[k] <= V]
        ck(not bad, 'no low-depth pd time in either completed stage')
        row['finite_min_pd_depth'] = min(depth[k] for k in pd if lo <= k < hi)
    return rows


def main():
    out = {'structural': first_tests(), 'entropy': entropy_family()}
    (HERE / 'structural.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))
