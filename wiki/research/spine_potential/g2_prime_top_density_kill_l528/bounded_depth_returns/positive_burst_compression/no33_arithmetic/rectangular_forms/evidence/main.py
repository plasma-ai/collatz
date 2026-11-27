"""Check rectangular certificates, kernel selection, and exact counterexamples.

From the repository root: uv run --no-sync python <this path>.
Exact integers/rationals use python-flint and gmpy2, with one FLINT thread.
Default checks all 37,448 local patterns through n=5, retained large forms,
and polynomial-relation constructions through n=8. Expected runtime: a few
minutes. --quick restricts patterns to n<=3, forms to M<=160, polynomial
relations to n<=4, and basis profiles to n<=8. Neither mode proves a uniform
height supplier or excludes an infinite orbit. All failure guards survive -O.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

from flint import fmpq_mat, fmpz_mat
from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / 'util'))

import polynomial
from checks import require
from rectangular import dominance_half, evaluate, kernel_basis, matrix, primitive, word


def counting_bound(n):
    """Return B_n^(n+1), an integer; comparisons need no floating point."""
    s = (7 * n**3 + 3 * n**2 + 2 * n) // 6
    return (2 * n + 1) ** n * 3 ** (2 * s)


def kernel_check(bits, m, n, r):
    a = matrix(bits, m, len(r) - 1, range(1, n + 1))
    require(
        a * fmpz_mat([r]).transpose() == fmpz_mat(n, 1),
        'Original rational local cancellation equations',
    )


def remove_factor(m, r, p=3):
    """Exact integral division by b*T-a, including the proved norm bound."""
    a, b = 2 ** (3 * m + 7), p ** (2 * m + 5)
    degree = max(k for k, x in enumerate(r) if x)
    require(degree > 0, 'A nonconstant evaluation-zero polynomial')
    s, carry = [0] * degree, 0
    for k in range(degree, 0, -1):
        numerator = r[k] + a * carry
        require(numerator % b == 0, 'Integral primitive-factor division')
        s[k - 1] = numerator // b
        carry = s[k - 1]
    require(r[0] == -a * s[0], 'Constant coefficient of the factorization')
    require(
        (b - a) * max(map(abs, s)) <= max(map(abs, r)),
        'Coefficient norm decreases by the proved factor',
    )
    return s + [0] * (len(r) - len(s))


def replay_forms(quick):
    cases = json.loads((BASE / 'assets' / 'forms.json').read_text())
    count = 0
    for case in cases:
        m, n, d, p = (case[k] for k in ('M', 'n', 'd', 'p'))
        if quick and m > 160:
            continue
        bits = word(case['class'], max(4096, m + 4 * d + 100), m)
        a = matrix(bits, m, d, range(1, n + 1), p)
        pairs = []
        for expected in case['forms']:
            r = expected['r']
            require(
                a * fmpz_mat([r]).transpose() == fmpz_mat(n, 1),
                'Retained vector solves its original local system',
            )
            fresh = evaluate(bits, m, r, p, include_pair=True)
            pairs.append(fresh.pop('_pair'))
            require(
                fresh == expected,
                'Primitive pair, full gcd and certified infinite tail',
            )
            require(
                dominance_half(m, r, p),
                'Each retained form satisfies the sufficient cone',
            )
            if m == 8 * n and d == 2 * n and p == 3:
                require(
                    max(map(abs, r)) ** (n + 1) <= counting_bound(n),
                    'Retained uniform vector meets the counting bound',
                )
                require(
                    fresh['gain_lower'] > 8 * n * n + 2 * n,
                    'Actual primitive price exceeds the uniform saving',
                )
            count += 1
        rank_two = any(
            a0 * b1 != b0 * a1
            for i, (a0, b0) in enumerate(pairs)
            for a1, b1 in pairs[i + 1 :]
        )
        if 'evaluated_rank_two' in case:
            require(rank_two == case['evaluated_rank_two'], 'Retained evaluation rank')
    require(count > 0 and (quick or count == 59), 'Full retained form coverage')


def factor_checks():
    rows = json.loads((BASE / 'assets' / 'factors.json').read_text())
    require([r['n'] for r in rows] == [8, 16, 24, 32], 'Gaussian factor input coverage')
    after_bits, gains = [85, 265, 547, 928], [1426, 5024, 10793, 18741]
    for row, size, gain in zip(rows, after_bits, gains, strict=True):
        m, n, d, r = (row[k] for k in ('M', 'n', 'd', 'r'))
        bits = word('ramp', m + 4 * d + 100, m)
        kernel_check(bits, m, n, r)
        require(
            evaluate(bits, m, r).get('evaluation_zero'), 'Exact zero evaluated pair'
        )
        require(
            max(map(abs, r)).bit_length() == row['R_height_bits'],
            'Initial factor height',
        )
        require(
            (max(map(abs, r)) ** (n + 1) <= counting_bound(n))
            == row['inside_counting_bound'],
            'Factor input against full counting bound',
        )
        s = remove_factor(m, r)
        kernel_check(bits, m, n, s)
        form = evaluate(bits, m, s)
        require(
            max(map(abs, s)).bit_length() == size and form['gain_lower'] == gain,
            'Recovered paid Gaussian certificate',
        )

    m, n, d = 64, 8, 16
    bits = word('thue_morse', 300, m)
    basis, _ = kernel_basis(matrix(bits, m, d - 2, range(-1, n + 1)))
    s = primitive([basis[0, k] for k in range(d - 1)])
    a, b = 2 ** (3 * m + 7), 3 ** (2 * m + 5)
    r = s
    for _ in range(2):
        r = [
            (b * r[k - 1] if k else 0) - (a * r[k] if k < len(r) else 0)
            for k in range(len(r) + 1)
        ]
    kernel_check(bits, m, n, r)
    require(evaluate(bits, m, r).get('evaluation_zero'), 'Double factor zero pair')
    for _ in range(2):
        r = remove_factor(m, r)
        kernel_check(bits, m, n, r)
    require(
        r[: len(s)] == s and not any(r[len(s) :]),
        'Recover the non-Gaussian pair exactly',
    )
    require(
        evaluate(bits, m, s)['gain_lower'] == 1363, 'Paid recovered Thue--Morse value'
    )


def projection_and_rank():
    m, n, d = 24, 3, 6
    bits = [0] * 200
    bits[18:27] = [0, 0, 1, 0, 0, 0, 0, 0, 0]
    a = matrix(bits, m, d, range(1, n + 1))
    left = fmpq_mat([[a[i, k] for k in (4, 5, 6)] for i in range(n)])
    right = fmpq_mat([[a[i, k] for k in range(4)] for i in range(n)])
    sol = -left.inv() * right
    for j, coefficient in enumerate((2465, 1953, 1224, 512)):
        require(
            Fraction(str(sol[2, j])) == Fraction(3**20 * coefficient, 17 * 2**36),
            'Exact universal projection identity',
        )
    witness = [
        740706201,
        143173535,
        -431523039,
        -798912881,
        -888488581,
        -494367705,
        3486784401,
    ]
    kernel_check(bits, m, n, witness)
    require(
        witness[-1] == 3**20 and 3**80 > counting_bound(3),
        'Nonzero projection exceeds the tight spanning budget',
    )

    for n in (1, 2):
        m, d = 8 * n, 2 * n
        rank_one = []
        for pattern in product((0, 1), repeat=3 * n):
            bits = [0] * (m + 4 * d + 100)
            bits[m - d : m + n] = pattern
            k, rank = kernel_basis(matrix(bits, m, d, range(1, n + 1)))
            require(rank == n, 'Full local row rank')
            pairs = []
            for i in range(k.nrows()):
                form = evaluate(bits, m, primitive(k.tolist()[i]), include_pair=True)
                if '_pair' in form:
                    pairs.append(form['_pair'])
            require(bool(pairs), 'Evaluation image is nonzero')
            if not any(
                a0 * b1 != b0 * a1
                for i, (a0, b0) in enumerate(pairs)
                for a1, b1 in pairs[i + 1 :]
            ):
                rank_one.append(''.join(map(str, pattern)))
        require(
            rank_one == (['010', '110'] if n == 1 else []),
            'Rank-two boundary and its two n=1 exceptions',
        )


def pattern_checks(quick):
    maxima, tight_failures = [4, 14, 32, 59, 93], [0, 0, 26, 2, 6]
    total = 0
    for n in range(1, 4 if quick else 6):
        m, d = 8 * n, 2 * n
        tight, loose = counting_bound(n), 3 ** (4 * n * n + 4 * n)
        maximum, failed_tight = 0, 0
        for pattern in product((0, 1), repeat=3 * n):
            bits = [0] * (m + n + 1)
            bits[m - d : m + n] = pattern
            basis, rank = kernel_basis(matrix(bits, m, d, range(1, n + 1)))
            require(rank == n and basis.rank() == n + 1, 'Exact full kernel dimension')
            all_tight, paid_cone = True, False
            for row in basis.tolist():
                r = primitive(row)
                norm = max(map(abs, r))
                inside = norm ** (n + 1) <= tight
                all_tight &= inside
                paid_cone |= inside and dominance_half(m, r)
                require(norm <= loose, 'Repaired spanning bound on each finite pattern')
                maximum = max(maximum, norm.bit_length())
            require(paid_cone, 'Finite pattern has a tight paid cone vector')
            failed_tight += not all_tight
            total += 1
        require(
            (maximum, failed_tight) == (maxima[n - 1], tight_failures[n - 1]),
            'Exact finite basis-height profile',
        )
        print(f'    patterns n={n}: {2 ** (3 * n)} checked', flush=True)
    require(total == (584 if quick else 37448), 'Complete stated pattern domain')


def basis_profiles(quick):
    for n in (4, 8) if quick else (4, 8, 12, 16):
        m, d = 8 * n, 2 * n
        for name in ('ramp', 'center', 'edge', 'thue_morse', 'random'):
            basis, rank = kernel_basis(
                matrix(word(name, m + 4 * d + 100, m), m, d, range(1, n + 1))
            )
            require(rank == n and basis.rank() == n + 1, 'Spanning family dimension')
            require(
                all(
                    max(map(abs, primitive(row))) ** (n + 1) <= counting_bound(n)
                    for row in basis.tolist()
                ),
                'Sampled full basis inside the tight bound',
            )
    for name, expected in zip(
        ('center', 'thue_morse', 'random'), (1310, 884, 712), strict=True
    ):
        a = matrix(word(name, 136, 32), 32, 8, range(1, 5))
        h, u = a.transpose().hnf(transform=True)
        require(
            h == u * a.transpose() and abs(int(u.det())) == 1,
            'Exact unimodular raw Hermite transformation',
        )
        size = max(
            abs(int(u[i, j])) for i in range(4, u.nrows()) for j in range(u.ncols())
        )
        require(
            size.bit_length() == expected and size > 3**80,
            'Raw Hermite output is not a paid short-family construction',
        )


def polynomial_checks(quick):
    profiles = json.loads((BASE / 'assets' / 'polynomial_profiles.json').read_text())
    for expected in profiles.values():
        n, name = expected['n'], expected['class']
        if quick and n > 4:
            continue
        result = polynomial.run(n, name, allspan=(name == 'center' and n in (6, 8)))
        require(
            result['evaluated_span_rank'] == n + 1,
            'Specialized polynomial relations span',
        )
        for key, value in expected.items():
            require(
                result[key] == value,
                f'Polynomial construction profile: {n}, {name}, {key}',
            )
        print(f'    polynomial relations n={n}, {name}: checked', flush=True)


def control_checks():
    require(
        3**41 < 2**65 and 5**72 > 2**120,
        'Ternary saving and quinary failure of this estimate',
    )
    for n in (1, 2, 3, 4, 8, 16, 32):
        e, v = 68 * n * n + 46 * n, 120 * n * n + 75 * n + 7
        require(
            (5 * 3**e) ** (n + 1) * counting_bound(n)
            < 2 ** ((v - 8 * n * n - 2 * n) * (n + 1)),
            'Exact tight precision margin',
        )
        require(
            5 * 3 ** (e + 4 * n * n + 4 * n) < 2 ** (v - 3 * n * n),
            'Exact repaired spanning margin',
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
            x == seed and len(seen) < 100 and all(t > 0 for t in seen),
            'Complete native positive cycle control',
        )
    # The same matrix and evaluation-factor algebra works at multiplier five.
    bits = word('thue_morse', 200, 24)
    basis, rank = kernel_basis(matrix(bits, 24, 6, range(1, 4), 5))
    require(rank == 3 and basis.rank() == 4, 'Quinary local-rank control')
    r = primitive(basis.tolist()[0])
    a, b = 2**79, 5**53
    multiplied = [
        (b * r[k - 1] if k else 0) - (a * r[k] if k < len(r) else 0)
        for k in range(len(r) + 1)
    ]
    require(
        remove_factor(24, multiplied, 5)[: len(r)] == r,
        'Quinary primitive evaluation-factor division',
    )

    # A short vector outside the cone is a failure of this sufficient criterion,
    # even when its actual quotient still avoids all positive source values.
    r = [-729, 12257, 5399, -55503, 45927, 0, 0]
    for pattern in ('000000011', '100000011'):
        bits = [0] * 200
        bits[18:27] = list(map(int, pattern))
        kernel_check(bits, 24, 3, r)
        require(
            max(map(abs, r)) ** 4 <= counting_bound(3) and not dominance_half(24, r),
            'Tight short-vector bound alone does not imply the cone',
        )
        require(
            evaluate(bits, 24, r)['ratio_between_1_and_3'],
            'Failed cone does not force a positive integer source root',
        )

    controls = json.loads((BASE / 'assets' / 'controls.json').read_text())
    require(len(controls) == 7, 'All retained omitted-zero and multiplier controls')
    for row in controls:
        m, n = row['M'], row['n']
        p = row.get('p', 3)
        bits = word(
            row.get(
                'class',
                'edge' if row['test'] == 'edge_sign_reflection' else 'thue_morse',
            ),
            4096,
            m,
        )
        forms = row.get('forms', [row.get('form')])
        if row['test'] == 'pair_even_only':
            orders = range(2, 2 * n + 1, 2)
        elif row['test'] == 'skip_first_zero':
            orders = range(2, n + 2)
        else:
            orders = range(1, n + 1)
        for form in forms:
            r = form['r']
            a = matrix(bits, m, len(r) - 1, orders, p)
            require(
                a * fmpz_mat([r]).transpose() == fmpz_mat(n, 1),
                'Control satisfies exactly its declared vanishing scheme',
            )
            require(
                evaluate(bits, m, r, p) == form,
                'Control retains the full primitive price',
            )


def main():
    arguments = evidence_parser(__doc__).parse_args()
    checker = Checker()
    jobs = [
        ('retained full primitive forms', lambda: replay_forms(arguments.quick)),
        ('uniform factor-removal controls', factor_checks),
        ('projection obstruction and rank boundary', projection_and_rank),
        (
            'all finite local-pattern selection tests',
            lambda: pattern_checks(arguments.quick),
        ),
        (
            'full basis and raw-Hermite comparisons',
            lambda: basis_profiles(arguments.quick),
        ),
        (
            'polynomial specialization and complete index prices',
            lambda: polynomial_checks(arguments.quick),
        ),
        ('integer price and native cycle controls', control_checks),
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
