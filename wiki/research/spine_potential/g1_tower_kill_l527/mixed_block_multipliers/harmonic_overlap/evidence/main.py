"""Exact polynomial and arithmetic controls; standard library, no output files.

Default and --quick agree. Optional numerical discovery is in produce.py.
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from arithmetic_tests import (  # noqa: E402
    bank_test,
    corrected_tape,
    orbit,
    periodic_controls,
    return_rows,
)


def circuit(xs, t, a=3):
    edges = [(1, xs[t + 1] - xs[t])] * a
    edges += [(1, xs[t + 4] - xs[t + 3])] * 2
    edges += [(-2, xs[t + 1] - xs[t + 3])] * 2
    edges += [(-1, xs[t + 2] - xs[t + 3])] * (a - 2)
    points, current = {(0, 0)}, (0, 0)
    for i, x in edges:
        current = (current[0] + i, current[1] + x)
        points.add(current)
    if current != (0, 0) or any(i < 0 or x < 0 for i, x in points):
        raise ValueError('invalid nonnegative closed circuit')
    return points


def replay_polynomials(check):
    rows = json.loads((HERE / 'assets/polynomial_trials.json').read_text())
    for index, row in enumerate(rows):
        xs = orbit(int(row['n']), row['N'])
        h = {(t, int(x)): value for t, x, value in row['h']}
        scale = row['denominator']
        check.check(f'normalization {index}', h.get((0, 0)) == scale)
        check.check(f'bidisk support {index}', all(t >= 0 and x >= 0 for t, x in h))
        out = Counter()
        for (t, x), value in h.items():
            for r, y in enumerate(xs):
                out[t + r, x + y] += value
        norm_h = Fraction(sum(v * v for v in h.values()), scale * scale)
        norm_product = Fraction(sum(v * v for v in out.values()), scale * scale)
        check.check(
            f'multiplier norm {index}', norm_h == Fraction(row['multiplier_energy'])
        )
        check.check(
            f'product norm {index}', norm_product == Fraction(row['product_energy'])
        )
        check.check(
            f'complete energy {index}', norm_h + norm_product == Fraction(row['energy'])
        )
        terminal = max(t for (t, _), value in out.items() if value)
        check.check(f'terminal row {index}', terminal == row['product_time'])
        check.check(
            f'untruncated terminal {index}',
            terminal == max(t for t, _ in h) + len(xs) - 1,
        )
        if 'locations' in row:
            support = {(0, 0)}
            for t in row['locations']:
                support = {
                    (i + j, x + y) for i, x in support for j, y in circuit(xs, t)
                }
            check.check(
                'separated support',
                len(support) == row['support'] and set(h) <= support,
            )
            R = Counter(
                (j - i, y - x) for i, x in enumerate(xs) for j, y in enumerate(xs)
            )
            tangent = support - {(0, 0)}
            forcing = sum(R[point] ** 2 for point in tangent)
            degree = max(
                sum(R[i - j, x - y] for j, y in tangent if (i, x) != (j, y))
                for i, x in tangent
            )
            check.check('separated forcing', forcing == row['forcing_squared'] == 6)
            check.check(
                'separated tangent degree',
                degree == row['tangent_offdiagonal_row_max'] == 6,
            )
            lower = Fraction(len(xs) + 1) - Fraction(forcing, len(xs) + 1 - degree)
            check.check(
                'separated class lower bound',
                lower == Fraction(row['exact_Gershgorin_lower']),
            )
            check.check('trial above class bound', norm_h + norm_product >= lower)


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    replay_polynomials(check)
    for a, c, n in [(3, 1, 9785245695), (3, -1, 33), (5, 1, 21)]:
        xs = orbit(n, 8, a, c)
        coefficients = [-a, a + 2, a - 2, -a - 2, 2]
        check.check(f'actual odd branches {a},{c}', all(x % 2 for x in xs[:4]))
        check.check(
            f'affine balance {a},{c}', sum(b * x for b, x in zip(coefficients, xs)) == 0
        )
        check.check(f'cardinality balance {a},{c}', sum(coefficients) == 0)
        check.check(
            f'time balance {a},{c}', sum(t * b for t, b in enumerate(coefficients)) == 0
        )
        check.check(f'positive circuit {a},{c}', len(circuit(xs, 0, a)) > 1)
    expected = [
        (9785245695, 16, 17, 149311, 49036781, 46),
        (
            28421783759099645432693444557934690303,
            64,
            65,
            1540747984876453119,
            143397702209100129805880471045,
            190,
        ),
    ]
    for n, D, A, m, next_m, clearance in expected:
        row = return_rows(n)['returns'][0]
        check.check(
            f'actual residual-one return {D}',
            (row['D'], row['A'], int(row['m']), int(row['mnext']), row['clearance'])
            == (D, A, m, next_m, clearance)
            and int(row['toll']) == 1,
        )
        check.check(f'integer core equation {D}', (1 << A) * next_m - 3**D * m == 1)
    bank = bank_test(27, 60)
    check.check(
        'same-word moving-source control',
        bank['bank'] == 1 and bank['original_nontrivial'] == 64,
    )
    for args in [(5, 24, 3, -1), (13, 24, 5, 1)]:
        check.check(f'control bank {args}', bank_test(*args)['new_nontrivial'] == 0)
    tape = corrected_tape(24)
    check.check('finite repaired word', tape['length'] == 1896 and tape['stages'] == 24)
    check.check('periodic control count', len(periodic_controls()) == 12)
    for target, denominator, expected_covariance in [
        ([5, 2, 2], [5, 2, 2], Fraction(-1, 5)),
        ([5, 2, 2], [1, 4, 4], Fraction(1, 2)),
    ]:
        covariance = sum(Fraction(v, d) for v, d in zip(target, denominator)) / 3
        covariance -= (
            Fraction(sum(target), 3) * sum(Fraction(1, d) for d in denominator) / 3
        )
        check.check(
            f'root covariance {expected_covariance}', covariance == expected_covariance
        )
    n = 33900343219744368874648456251823985774726782171489042407263334407935
    xs = orbit(n, 185)
    valuations = []
    for i, x in enumerate(xs):
        for y in xs[i + 1 :]:
            d, valuation = abs(x - y), 0
            if not d:
                raise ValueError('conditional constant needs distinct states')
            while d % 3 == 0:
                d //= 3
                valuation += 1
            valuations.append(valuation)
    check.check('exact high-modulus constant threshold', max(valuations) == 60)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
