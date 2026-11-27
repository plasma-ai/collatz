import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)
from . import compatibility, gaussian_lifts
from .series import binary_series

ASSETS = Path(__file__).resolve().parents[1] / 'assets'

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def run(quick=False):
    compatibility.CHECKER = gaussian_lifts.CHECKER = CHECKER
    compatibility.OUTPUT.mkdir(parents=True, exist_ok=True)
    out = []
    for kind, D, J in [('zero', 40, 4), ('zero', 80, 8), ('alt', 80, 8)] + [
        (kind, D, D // 10)
        for D in ((160,) if quick else (160, 320))
        for kind in ('zero', 'alt', 'rand')
    ]:
        row = compatibility.run(kind, D, J)
        data = json.loads(
            (compatibility.OUTPUT / f'elimination_{kind}_{D}_{J}.json').read_text()
        )
        if (kind, D) == ('zero', 40):
            check(
                data['pivots']['10'] == {'10': '2', '7': '-1'},
                'explicit primitive pivot two',
            )
        if (kind, D) == ('zero', 80):
            check(
                any(
                    z['n'] == 114 and z['pivot'] == 47 and z['coefficient'] == '15'
                    for z in data['debt']
                ),
                'actual odd pivot fifteen',
            )
        if (kind, D) == ('alt', 80):
            check(
                any(
                    z['n'] == 120 and z['pivot'] == 41 and z['coefficient'] == '3'
                    for z in data['debt']
                ),
                'actual odd pivot three',
            )
        if D >= 160:
            aa, bb = map(int, data['evaluation']['evaluated_primitive'])
            check(
                aa > 0 and bb > 0 and aa + 243 * bb > 2 ** row['exact_e'],
                'particular primitive pair fails its exact norm test',
            )
        out.append(row)
    for n in (3, 4) if quick else (3, 4, 6, 8, 12):
        row = gaussian_lifts.run(n)
        data = json.loads(
            (gaussian_lifts.OUTPUT / f'gaussian_lift_{n}.json').read_text()
        )
        first = data['rows'][0]
        a, b = int(first['a']), int(first['b'])
        if n in (3, 4, 6):
            check(-F(a, 243 * b) > 1, 'first Gaussian row has a real root above one')
            second = data['rows'][1]
            check(
                int(second['a']) * int(second['b']) > 0,
                'second Gaussian row has matching signs',
            )
        else:
            check(a * b > 0, 'first Gaussian row has matching signs')
        out.append(row)
    for D, L, J in ((160, 289, 0), (160, 289, 16), (320, 577, 0), (320, 577, 32)):
        if quick and D == 320:
            continue
        z = json.loads((ASSETS / f'weighted_coset_binary_{D}_{L}_{J}.json').read_text())
        cs = binary_series(L + D)
        Q = z['Q']
        P = [sum(Q[j] * cs[n - j] for j in range(n + 1)) for n in range(D + 1)]
        x = F(2, 3)
        if 'P' in z:
            check(P == z['P'], 'unit-cone finite convolution')
        evaluated = [
            sum(pol[j] * 2**j * 3 ** (D - j) for j in range(D + 1)) for pol in (P, Q)
        ]
        check(
            evaluated == list(map(int, z['evaluated'])),
            'unit-cone exact reconstructed evaluations',
        )
        check(
            all(
                sum(Q[j] * cs[n - j] for j in range(D + 1)) == 0
                for n in range(D + 1, L)
            ),
            'unit-cone contact',
        )
        tau = sum(abs(Q[j]) * x**j for j in range(1, D + 1))
        check(Q[0] == 1 and tau < 1, 'actual unit-constant positive cone')
        if 'cover_basis_Q' not in z:
            out.append(
                {
                    'D': D,
                    'L': L,
                    'J': J,
                    'unit_cone': True,
                    'euclidean_cover': 'no retained basis; no covering verdict',
                }
            )
            continue
        for q in z['cover_basis_Q']:
            check(
                q[0] == 0 and all(q[j] == 0 for j in range(1, J + 1)),
                'cover basis homogeneous restrictions',
            )
            check(
                all(
                    sum(q[j] * cs[n - j] for j in range(D + 1)) == 0
                    for n in range(D + 1, L)
                ),
                'cover basis actual contact',
            )
        weights = [2**j * 3 ** (D - j) for j in range(D + 1)]
        B = fmpq_mat(
            [[q[j] * weights[j] for j in range(D + 1)] for q in z['cover_basis_Q']]
        )
        t = fmpq_mat([[Q[j] * weights[j] for j in range(D + 1)]])
        gram = B * B.transpose()
        perp = t - (t * B.transpose() * gram.inv()) * B
        delta = (sum(a * a for a in perp.tolist()[0]) - 3 ** (2 * D)) / 3 ** (2 * D)
        gg = gram.tolist()
        lengths = []
        for k in range(B.nrows()):
            val = gg[k][k]
            lengths.append(val)
            for i in range(k + 1, B.nrows()):
                for j in range(k + 1, B.nrows()):
                    gg[i][j] -= gg[i][k] * gg[k][j] / val
        bound = D * (delta + sum(lengths) / (4 * 3 ** (2 * D)))
        check(
            bound < 1, 'exact Euclidean sufficient covering test for restricted windows'
        )
        out.append(
            {
                'D': D,
                'L': L,
                'J': J,
                'unit_cone': True,
                'euclidean_cover': bool(bound < 1),
            }
        )
    return out
