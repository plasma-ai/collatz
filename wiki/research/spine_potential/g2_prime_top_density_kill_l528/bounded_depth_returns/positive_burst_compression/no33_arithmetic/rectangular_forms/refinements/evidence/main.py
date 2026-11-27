"""Exact real-gap, periodic-window and polynomial degree/pair checks.

Run with uv run --no-sync python <this path>. The default checks 2062 periodic
forms, all 584 local words through n=3, the exact degree-nine obstruction,
assignment inequalities through n=128, and reconstructed polynomial families
through n=12. Expected runtime: several minutes, one FLINT thread, below 3 GiB.
--quick limits exhaustive periodic words to period four, the periodic larger
orders to n=4, and reconstructed polynomial families to n<=4. It still checks
all 584 small local words and the exact counterexamples. No finite result
proves a cofinal supplier. Failure guards remain active under python -O.
"""

from __future__ import annotations

import contextlib
from fractions import Fraction as F
from itertools import product
import io
import json
from pathlib import Path
import sys

from flint import fmpz_mat
from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parents[1] / 'evidence' / 'util'))
sys.path.insert(0, str(BASE / 'util'))

from checks import require
from rectangular import cumulative, dominance_half, evaluate, kernel_basis, matrix, word
import periodic
import unit


def degree_bound(n):
    return F(n * (n + 1) * (n + 2), 6) + (n + 1) * max(
        F(t * (3 * n - 2 * t), 2) for t in range(n + 1)
    )


def assignment(n):
    dp = [None] * (n + 1)
    dp[0] = 0
    for k in range(2 * n, -1, -1):
        for i in range(n, 0, -1):
            if dp[i - 1] is None:
                continue
            value = dp[i - 1] + k * (k + 1) // 2 - i * k
            if dp[i] is None or value > dp[i]:
                dp[i] = value
    return F(dp[n]) + F(n * (n + 1) * (n + 2), 6)


def inequalities():
    for n in range(1, 129):
        d = degree_bound(n)
        cols = (2 * n + 1) * (n * n + 1)
        rank = n * (n * n + 1) + d
        require(d == assignment(n), 'Independent exact assignment maximization')
        require(0 < rank < cols and rank / (cols - rank) < 7, 'Counting exponent bound')
        require(d <= F((n + 1) * (35 * n * n + 16 * n), 48), 'Degree envelope')
        require(
            n * (n - 4) * (n - 5) + 42 > 0, 'Strict positive degree-counting polynomial'
        )
    require(3**41 < 2**65, 'Rational upper bound on log2(3)')
    require(3**306 < 2**485, 'Period-nine paid-margin rational inequality')
    require(3**12 > 2**19, 'Lower bound used in period-ten obstruction')
    require(9 * F(8, 9) ** 36 * F(128, 243) < F(1, 3), 'Uniform periodic cone')
    for n in range(25, 129):
        require(
            F(34, 41) * n * n - F(330, 41) * n + 1 > F(n * n, 2),
            'Reanchored complete margin',
        )
    for n in range(364, 513):
        require(
            F(7 * n * n - 1273 * n, 34) + 5 > F(n * n, 10),
            'Period-nine complete margin',
        )


def periodic_checks(quick):
    count = 0
    for r in range(1, 5 if quick else 11):
        for pattern in product((0, 1), repeat=r):
            periodic.build(pattern, 2)
            count += 1
        print(f'    exact periodic words r={r}: {2**r}', flush=True)
    period_ten = []
    for r in (2, 3, 6, 9, 10):
        pattern = tuple((j * j + 3 * j + 1) % 5 % 2 for j in range(r))
        for n in (4,) if quick else (4, 8, 12):
            result = periodic.build(pattern, n)
            if r == 10:
                period_ten.append(result['primitive_gain'])
            count += 1
    require(
        period_ten == ([34] if quick else [34, -38, -191]),
        'Full primitive period-ten counterprofile',
    )
    control = periodic.build((0, 0, 1), 4, p=5)
    require(
        control['primitive_gain'] == -3671 and control['raw_margin'] < -3765,
        'Full quinary price control',
    )
    require(count + 1 == (36 if quick else 2062), 'Declared periodic input coverage')


def pair_rank(bits, m, selected):
    pairs = []
    for row in selected:
        result = evaluate(bits, m, row['r'], include_pair=True)
        pair = result.get('_pair')
        if pair:
            pairs.append([int(x) for x in pair])
    return fmpz_mat(pairs).rank() if pairs else 0


def small_words():
    failures, exceptions, total = [], [], 0
    for n in (1, 2, 3):
        for code in range(2 ** (3 * n)):
            name = 'bits:' + format(code, f'0{3 * n}b')
            bits, _, _, _ = unit.system(n, name, 1)
            c = cumulative(bits)
            m = 8 * n
            for i in range(1, n + 1):
                exps = [
                    -i * k + k * (k + 1) // 2 + c[m + i - k] - c[m + i]
                    for k in range(2 * n + 1)
                ]
                for k, e in enumerate(exps):
                    h = i - k
                    u = h * (h - 1) // 2 + c[m + h] - c[m]
                    require(e - min(exps) == u, 'Exact Toeplitz normalization')
                    require(
                        abs(h) * (abs(h) - 1) // 2 <= u <= abs(h) * (abs(h) + 1) // 2,
                        'Quadratic degree envelope',
                    )
            with contextlib.redirect_stdout(io.StringIO()):
                row = unit.run(n, name, True, 1)
            require(
                row['rank'] <= n * (n * n + 1) + degree_bound(n),
                'Filtered rank inequality',
            )
            require(
                min(v['conservative_margin'] for v in row['selected']) > 0,
                'Every selected finite vector has its full paid margin',
            )
            pr = pair_rank(bits, m, row['selected'])
            if n >= 2:
                require(pr == 2, 'Paid paired repair at every n=2,3 word')
            elif pr == 1:
                exceptions.append(name[5:])
            else:
                require(pr == 2, 'Nonexceptional order-one pair rank')
            if row['selected_rank'] < n + 1:
                failures.append((n, name[5:]))
            total += 1
        print(f'    polynomial local words n={n}: {2 ** (3 * n)}', flush=True)
    require(
        total == 584 and len(failures) == 26 and all(n == 3 for n, _ in failures),
        'Exact full-spanning failure coverage',
    )
    require(exceptions == ['010', '110'], 'Order-one pair-rank boundary')


def degree_witness():
    # The nullities are reconstructed directly rather than inferred from the
    # basis returned by the integer kernel construction.
    profile = []
    for degree in range(13):
        _, rows, cols, _ = unit.system(3, 'bits:001000000', degree_override=degree)
        a = fmpz_mat([[r.get(k, 0) for k in range(cols)] for r in rows])
        profile.append(cols - a.rank())
    mu = [2, 4, 5, 10]
    require(
        profile == [sum(max(0, degree - u + 1) for u in mu) for degree in range(13)],
        'Exact complete degree profile (2,4,5,10)',
    )
    require(
        (profile[8], profile[9], profile[10]) == (16, 19, 23),
        'Witness filtered dimensions',
    )
    for degree, image_rank, last_height, margin in ((9, 3, 17, 104), (10, 4, 33, 88)):
        with contextlib.redirect_stdout(io.StringIO()):
            row = unit.run(3, 'bits:001000000', True, degree_override=degree)
        bits, _, _, _ = unit.system(3, 'bits:001000000', degree_override=degree)
        require(
            row['selected_rank'] == image_rank and row['max_poly_height'] == 1,
            'Witness specialized rank and full coefficient height',
        )
        require(
            pair_rank(bits, 24, row['selected']) == 2,
            'Witness already has two evaluated directions',
        )
        # Explicit lower bounds avoid using a basis choice as a theorem.
        require(
            max(v['height_bits'] for v in row['selected']) <= last_height,
            'Witness last selected height',
        )
        require(
            min(v['conservative_margin'] for v in row['selected']) >= margin,
            'Witness full denominator margin',
        )


def profiles(quick):
    inputs = json.loads((BASE / 'assets/profiles.json').read_text())
    count = 0
    for case in inputs:
        n = case['n']
        if quick and n > 4:
            continue
        with contextlib.redirect_stdout(io.StringIO()):
            row = unit.run(
                n,
                case['name'],
                True,
                1,
                anchor_scale=case['M'] // n,
                method=case['method'],
            )
        require(
            row['selected_rank'] == case['selected_rank'],
            'Retained family rational span',
        )
        require(
            row['max_poly_height'] == case['max_poly_height'],
            'Reconstructed full polynomial coefficient price',
        )
        require(
            max(v['height_bits'] for v in row['selected']) == case['last_height_bits'],
            'Last selected vector paid',
        )
        require(
            min(v['conservative_margin'] for v in row['selected'])
            == case['min_margin'],
            'Complete original prefix and vector margin',
        )
        if case['M'] == 18 * n:
            require(
                row['max_poly_height'] <= 2 ** (16 * n * n) and not row['saturated'],
                'Paired-budget test does not assume saturation',
            )
        print(
            f'    polynomial family {case["name"]} n={n} M={case["M"]} passed',
            flush=True,
        )
        count += 1
    require(count == (3 if quick else 12), 'Declared reconstructed profile coverage')


def real_gap_and_controls():
    q, z = F(8, 9), F(128, 243)
    case = json.loads((BASE / 'assets/cone.json').read_text())
    n, r = case['n'], case['r']
    m, d = 8 * n, 2 * n
    bits = [0] * (m + 4 * d + 100)
    bits[m - d : m + n] = list(map(int, case['word']))
    a = matrix(bits, m, d, range(1, n + 1))
    require(
        a * fmpz_mat([r]).transpose() == fmpz_mat(n, 1),
        'Counterexample satisfies original local equations',
    )
    t = q**m * z
    rho = (d + 1) * q ** (40 * n * n + 4 * n - 1) * z ** (9 * n + 1) / (1 - t)
    value = sum((r[k] * t**k for k in range(d + 1)), F(0))
    norm = max(map(abs, r))
    require(
        not dominance_half(m, r) and abs(r[0]) <= 3 * t * norm,
        'Returned vector fails both sufficient cones',
    )
    require(
        126 * abs(value) > 2**287 * norm * rho,
        'Explicit real-gap bound still passes by more than 287 bits',
    )
    require(norm.bit_length() == 63, 'Complete retained vector height')
    # Raw triangular pivots need not have only prime factors 2 and 3.
    hnf = json.loads((BASE / 'assets/hnf.json').read_text())
    k, _ = kernel_basis(matrix(word('center', 200, 24), 24, 6, range(1, 4)))
    h = k.hnf()
    require(
        h.tolist() == hnf['hnf'] and int(h[2, 2]) == 17 * 2**18,
        'Exact nonsmooth Hermite pivot',
    )
    for p, sign, seed in (
        (3, -1, 1),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, 1, 13),
        (5, 1, 17),
    ):
        x, seen = seed, []
        while x not in seen and len(seen) < 100:
            seen.append(x)
            x = x // 2 if x % 2 == 0 else (p * x + sign) // 2
        require(
            x == seed and len(seen) < 100 and min(seen) > 0,
            'Native sign and multiplier cycles remain intact',
        )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    jobs = [
        ('assignment, counting and exact paid inequalities', inequalities),
        (
            'periodic Gaussian windows with every evaluated price',
            lambda: periodic_checks(args.quick),
        ),
        ('all small polynomial words and paired repairs', small_words),
        ('exact degree-nine full-span refutation', degree_witness),
        (
            'unit-elimination families and the larger paid budget',
            lambda: profiles(args.quick),
        ),
        (
            'explicit real gap, nonsmooth pivot and native controls',
            real_gap_and_controls,
        ),
    ]
    for name, job in jobs:
        try:
            job()
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
