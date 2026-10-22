"""Exact finite evidence for the rational reset-budget obstruction.

From the repository root:
uv run --no-sync python \
wiki/theory/g1_tower/L826_rational_reset_budget_obstruction/evidence/main.py

Default and --quick replay the same two finite stages in a few seconds.
Exact integers and Fraction only; dependencies are stdlib and tools.
The retained asset pins construction inputs, stage lengths and valuations.
The checks cover 372 rational blocks, their positional scores through the
next run start, and actual blocks from the 1024 odd seeds in [1, 2047].
The infinite H1 claim and existence of all later stages use the written
proof, not an extrapolation from this diagnostic. No files are written.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def valuation(value: Fraction | int, prime: int) -> int:
    value = Fraction(value)
    if value == 0:
        raise ValueError('Zero has no finite valuation')

    def order(n: int) -> int:
        result = 0
        while n % prime == 0:
            n //= prime
            result += 1
        return result

    return order(value.numerator) - order(value.denominator)


def reset(m: Fraction, d: int, g: int, following: int) -> Fraction:
    return (3**d * m + 2**g - 1) / 2**(g + following)


def step(n: int) -> int:
    return (3 * n + 1) // 2 if n % 2 else n // 2


def check_stages(checks: Checker, data: dict) -> None:
    m = Fraction(*data['initial_core'])
    d = data['initial_depth']
    checks.check('registered initial state', m == 1 and d == 2)
    checks.check('two registered reset stages', len(data['stages']) == 2)
    rows = []
    for number, expected in enumerate(data['stages']):
        g = 2 * 3**(d - 1)
        following = (4 * d + 2 * g) // 3
        target = Fraction(2**(g + following), 3**d)
        count = 0
        while count == 0 or m < target:
            later = reset(m, d, 1, d)
            rows.append((d, 1, d, m, later))
            m = later
            count += 1
            if count > 10000:
                raise ArithmeticError('Registered finite stage bound exhausted')
        later = reset(m, d, g, following)
        rows.append((d, g, following, m, later))
        observed = {
            'depth': d,
            'gap': g,
            'next_depth': following,
            'ordinary_blocks': count,
            'valuation_before': valuation(m, 3),
            'valuation_after': valuation(later, 3),
        }
        checks.check(f'exact stage {number + 1} witness', observed == expected)
        checks.check(f'stage {number + 1} costly reset',
                     valuation(m, 3) == 0 and valuation(later, 3) >= d
                     and valuation(2**g - 1, 3) == d
                     and 3 * following > 2 * g)
        m, d = later, following

    checks.check('372 constructed blocks', len(rows) == 372)
    checks.check('positive normalized real floors',
                 all(a >= 1 and b >= 1 for _, _, _, a, b in rows))
    checks.check('dyadic cores and nonnegative ternary valuations',
                 all(a.denominator & (a.denominator - 1) == 0
                     and b.denominator & (b.denominator - 1) == 0
                     and valuation(a, 3) >= 0 and valuation(b, 3) >= 0
                     for _, _, _, a, b in rows))
    checks.check('exact positive-carry recurrence',
                 all(2**(g + following) * b == 3**d * a + 2**g - 1
                     for d, g, following, a, b in rows))
    checks.check('strictly decreasing run-start scores',
                 all(3 * following < 5 * d + 2 * g
                     for d, g, following, _, _ in rows))
    checks.check('pd depth lower bound at every block',
                 all(3 * following - 2 * g >= 3 * d - 2
                     for d, g, following, _, _ in rows))

    depths = []
    predicted = []
    branch_floors = True
    endpoints = True
    for d, g, following, before, after in rows:
        x = 2**d * before - 1
        for remaining in range(d, 0, -1):
            depths.append(remaining)
            predicted.append(5 * remaining >= 3 * following - 2 * g)
            branch_floors = branch_floors and x > 0 and x + 1 >= 2**remaining
            x = (3 * x + 1) / 2
        for _ in range(g):
            depths.append(0)
            predicted.append(False)
            branch_floors = branch_floors and x > 0 and x + 1 >= 1
            x /= 2
        endpoints = endpoints and x == 2**following * after - 1
    depths.append(rows[-1][2])
    scores = [3 * depth - 2 * time for time, depth in enumerate(depths)]
    maximum = scores[-1]
    observed_pd = []
    for score in reversed(scores[:-1]):
        maximum = max(maximum, score)
        observed_pd.append(score == maximum)
    observed_pd.reverse()
    checks.check('prescribed affine branches give block endpoints', endpoints)
    checks.check('positive rational states and all positional depth floors', branch_floors)
    checks.check('direct suffix-score inventory agrees with formula',
                 observed_pd == predicted and any(observed_pd))

    first_core = rows[0][4]
    first_state = 2**rows[0][2] * first_core - 1
    checks.check('first binary-normalization failure retained',
                 first_core == Fraction(*data['first_core'])
                 and first_core.denominator != 1
                 and first_state == data['first_state'] == 4)
    actual = 3
    for _ in range(3):
        actual = step(actual)
    checks.check('actual next branch is even, prescribed next branch odd',
                 actual == first_state and actual % 2 == 0 and rows[1][0] == 2)


def actual_block(n: int) -> tuple[int, int, int, int, int, int, int]:
    d = valuation(n + 1, 2)
    m = (n + 1) // 2**d
    state = n
    for _ in range(d):
        if state % 2 != 1:
            raise ArithmeticError('An actual odd-run guard failed')
        state = step(state)
    g = 0
    while state % 2 == 0:
        state = step(state)
        g += 1
    following = valuation(state + 1, 2)
    later = (state + 1) // 2**following
    return d, g, following, valuation(m, 3), valuation(later, 3), m, later


def check_integer_controls(checks: Checker, data: dict) -> None:
    recurrence_okay = True
    valuations_okay = True
    reset_cost_okay = True
    cases = set()
    count = 0
    for n in range(1, 2048, 2):
        d, g, following, e, later_e, m, later = actual_block(n)
        recurrence_okay = recurrence_okay and (
            2**(g + following) * later == 3**d * m + 2**g - 1)
        a = d + e
        b = 0 if g % 2 else 1 + valuation(g, 3)
        cases.add((g % 2, (a > b) - (a < b)))
        valuations_okay = valuations_okay and b == valuation(2**g - 1, 3)
        valuations_okay = valuations_okay and (
            later_e == min(a, b) if a != b else later_e >= a)
        if later_e >= d:
            reset_cost_okay = reset_cost_okay and g % (2 * 3**(d - 1)) == 0
        count += 1
    checks.check('1024 actual odd-seed block identities',
                 count == 1024 and recurrence_okay)
    checks.check('actual valuation laws, unequal and cancellation cases',
                 valuations_okay and (0, 0) in cases
                 and (0, 1) in cases and (0, -1) in cases and (1, 1) in cases)
    checks.check('actual high-reset divisibility cost', reset_cost_okay)
    row = actual_block(data['actual_reset_seed'])
    checks.check('genuine integer cancellation witness',
                 list(row[:5]) == data['actual_reset'])
    checks.check('positive carrier is necessary in the pinned recurrence',
                 2**(row[1] + row[2]) * row[6] != 3**row[0] * row[5]
                 and 2**(row[1] + row[2]) * row[6]
                 != 3**row[0] * row[5] - (2**row[1] - 1))


def main() -> int:
    parser = evidence_parser(__doc__)
    parser.add_argument('--asset', type=Path,
                        default=Path(__file__).parent / 'assets' / 'witnesses.json')
    args = parser.parse_args()
    data = json.loads(args.asset.read_text())
    checks = Checker()
    check_stages(checks, data)
    check_integer_controls(checks, data)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
