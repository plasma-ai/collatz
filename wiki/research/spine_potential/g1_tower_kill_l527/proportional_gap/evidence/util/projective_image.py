"""Exact odd lifts and full payment for retained independent source-image pairs."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flint import fmpz_mat

from .core import bank, vp
from .exact import require
from .image_exterior import data
from .image_reduction import determinant, gauss, norm2


def coordinates(v, rows):
    A, B = rows
    d = determinant(A, B)
    x = v[0] * B[1] - v[1] * B[0]
    y = A[0] * v[1] - A[1] * v[0]
    require(x % d == 0 and y % d == 0, 'actual integral source-image lift')
    return [x // d, y // d]


def profile(pair, K, a, eta):
    u, v = pair
    require(
        2 * abs(sum(x * y for x, y in zip(u, v))) <= norm2(u) <= norm2(v),
        'exact first and second Euclidean minima',
    )
    results = []
    for row in pair:
        ct = math.gcd(*row)
        prim = [x // ct for x in row]
        V = K - vp(ct, 2)
        bits = sum(map(abs, prim)).bit_length()
        rho = bank(a, eta, 10, V + 64)
        ev = (prim[0] * rho + prim[1]) % (1 << (V + 64))
        require(ev != 0 and vp(ev, 2) >= V, 'independent original-bank value replay')
        results.append(dict(primitive=prim, margin=V - bits, content=ct, lower=V))
    require(
        determinant(*(x['primitive'] for x in results)) != 0,
        'primitive pair remains independent',
    )
    return results


def run():
    saved = json.loads(
        (
            Path(__file__).resolve().parents[1] / 'assets/projective_pairs.json'
        ).read_text()
    )
    require(
        [(r['h'], r['a'], r['eta']) for r in saved]
        == [(6, 3, 1), (10, 3, 1), (6, 3, -1), (6, 5, 1)],
        'full retained pair and control domain',
    )
    result = []
    for row in saved:
        h, a, eta = row['h'], row['a'], row['eta']
        rec, I, Kmin = data(h, a, eta, raw=True)
        d = (234 * h * h + 804 * h + 78 + 19) // 20
        K = d + (65 * h * h + 890 * h + 622 + 19) // 20
        I = [[x * 2 ** (K - Kmin) for x in v] for v in I]
        J = abs(determinant(*I))
        j = vp(J, 2)
        odd = J >> j
        pair = [[int(x, 16) for x in v] for v in row['pair_hex']]
        H = fmpz_mat(I + [[1 << j, 0], [0, 1 << j]]).hnf()
        sat = [
            [int(H[i, k]) for k in range(2)]
            for i in range(H.nrows())
            if any(H[i, k] for k in range(2))
        ]
        require(
            len(sat) == 2 and abs(determinant(*sat)) == 1 << j,
            'exact odd-saturated index',
        )
        require(
            abs(determinant(*pair)) == 1 << j,
            'retained pair spans the entire odd saturation',
        )
        for v in pair:
            coordinates(v, sat)
            coeff = coordinates([odd * x for x in v], I)
            require(
                [sum(coeff[k] * I[k][l] for k in range(2)) for l in range(2)]
                == [odd * x for x in v],
                'source lift reconstructs every coefficient',
            )
            ct = math.gcd(*v)
            lifted_content = math.gcd(*(odd * x for x in v))
            require(lifted_content == odd * ct, 'exact full odd-content cancellation')
            require(ct & (ct - 1) == 0, 'minima have no nontrivial odd content')
        satprof = profile(pair, K, a, eta)
        oldprof = profile(gauss(*I), K, a, eta)
        margins = (min(x['margin'] for x in oldprof), min(x['margin'] for x in satprof))
        expected = {
            (6, 3, 1): (297, 537),
            (10, 3, 1): (744, 1187),
            (6, 3, -1): (297, 537),
            (6, 5, 1): (182, 540),
        }
        require(
            margins == expected[h, a, eta], 'full independent-pair coefficient payments'
        )
        result.append(
            dict(
                h=h,
                a=a,
                eta=eta,
                K=K,
                index2=j,
                margins=margins,
                second_min_log=math.log2(norm2(pair[1])) / 2,
            )
        )
    # An exact bounded-excess countermodel; the formula is all-order in the proof.
    for K in (12, 30, 80):
        M = 1
        I = [[2, -2 * M], [0, 1 << K]]
        b1, b2 = gauss(*I)
        require(abs(determinant(*I)) == 1 << (K + 1), 'countermodel bounded excess')
        require(norm2(b1) == 8, 'countermodel uniformly short annihilator')
        require(b1[0] * M + b1[1] == 0, 'countermodel same integer root')
        require(
            K - (abs(b2[0]) + abs(b2[1])).bit_length() <= 1,
            'countermodel paid second margin bounded',
        )
    return result
