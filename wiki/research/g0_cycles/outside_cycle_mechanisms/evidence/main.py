"""Check the finite diagnostics for two proposed cycle-exclusion interfaces.

Run from the repository root with:
  uv run --no-sync python \\
    wiki/research/g0_cycles/outside_cycle_mechanisms/evidence/main.py

Input: assets/controls.json, exact primitive integer and rational cycles.
Arithmetic: integers and fractions only; standard library and tools.Checker.
Coverage: literal rows, full shortcut least periods, valuation conservation,
pair-group rank, rank-preserving sign normalization, fixed-support inflation
at every anchor, pair-set statistics, and the specified scaling controls.
This finite suite does not prove an external theorem or exclude unknown cycles.
Expected runtime: a few seconds. There is no reduced mode or output cache.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from math import gcd, lcm, prod
from pathlib import Path

from tools import Checker, evidence_parser


def factor(n: int) -> dict[int, int]:
    """Factor the small nonzero integers used by this diagnostic suite."""
    n = abs(n)
    if n == 0:
        raise ValueError('valuation of zero')
    out: dict[int, int] = {}
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            out[divisor] = out.get(divisor, 0) + 1
            n //= divisor
        divisor += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def valuations(x: Fraction) -> dict[int, int]:
    """Return signed prime valuations of a nonzero rational."""
    out = factor(x.numerator)
    for p, exponent in factor(x.denominator).items():
        out[p] = out.get(p, 0) - exponent
    return {p: exponent for p, exponent in out.items() if exponent}


def rational_rank(rows: list[list[int]]) -> int:
    """Compute row rank by exact Gaussian elimination."""
    matrix = [[Fraction(x) for x in row] for row in rows]
    pivot = 0
    for column in range(len(matrix[0])):
        candidate = next(
            (i for i in range(pivot, len(matrix)) if matrix[i][column]), None
        )
        if candidate is None:
            continue
        matrix[pivot], matrix[candidate] = matrix[candidate], matrix[pivot]
        lead = matrix[pivot][column]
        matrix[pivot] = [x / lead for x in matrix[pivot]]
        for i in range(len(matrix)):
            if i != pivot:
                lead = matrix[i][column]
                matrix[i] = [x - lead * y for x, y in zip(matrix[i], matrix[pivot])]
        pivot += 1
        if pivot == len(matrix):
            break
    return pivot


def pair_rank(pairs: list[tuple[Fraction, Fraction]]) -> int:
    """Compute multiplicative rank, discarding only finite sign torsion."""
    primes = sorted({p for pair in pairs for x in pair for p in valuations(x)})
    rows = [[valuations(x).get(p, 0) for x in pair for p in primes] for pair in pairs]
    return rational_rank(rows)


def set_statistics(states: list[Fraction]) -> list[int]:
    """Return sumset size, product-set size and multiplicative energy."""
    sums = {x + y for x in states for y in states}
    products = Counter(x * y for x in states for y in states)
    return [len(sums), len(products), sum(count * count for count in products.values())]


def unit_pairs(
    m: int, c: int, states: list[Fraction]
) -> list[tuple[Fraction, Fraction]]:
    """Retain the exact affine offset in normalized unit equations."""
    return [(-m * x / c, (m * x + c) / c) for x in states]


def prime_support(pairs: list[tuple[Fraction, Fraction]]) -> set[int]:
    """Fix a support containing all pair entries and the growth multiplier."""
    return {2, 3} | {p for pair in pairs for x in pair for p in valuations(x)}


def check_fixture(checker: Checker, fixture: dict) -> None:
    """Verify one stored cycle and each proposed operation on all its anchors."""
    name = fixture['name']
    m, c = fixture['m'], fixture['c']
    states = [Fraction(x) for x in fixture['states']]
    word = fixture['word']
    k = len(states)
    valid = (
        k > 0
        and len(word) == k
        and len(set(states)) == k
        and all(x and x.numerator % 2 and x.denominator % 2 for x in states)
        and all(isinstance(a, int) and a >= 1 for a in word)
        and m % 2 == 1
        and c % 2 == 1
    )
    if not checker.check(f'{name}: distinct odd states and positive exponents', valid):
        return

    rows = [m * x + c for x in states]
    exact = all(
        row == 2**a * states[(i + 1) % k] and valuations(row).get(2, 0) == a
        for i, (row, a) in enumerate(zip(rows, word))
    )
    checker.check(f'{name}: literal rows and exact valuations', exact)

    full = []
    x = states[0]
    for _ in range(sum(word)):
        full.append(x)
        x = (m * x + c) / 2 if x.numerator % 2 else x / 2
    checker.check(
        f'{name}: full shortcut closure and least period',
        x == states[0] and len(set(full)) == sum(word),
    )
    checker.check(
        f'{name}: product identity', prod(rows) == 2 ** sum(word) * prod(states)
    )
    primes = {p for x in states + rows for p in valuations(x)}
    balances = {
        p: sum(valuations(x).get(p, 0) for x in rows)
        - sum(valuations(x).get(p, 0) for x in states)
        for p in primes
    }
    checker.check(
        f'{name}: every prime balance is accounted for',
        all(value == (sum(word) if p == 2 else 0) for p, value in balances.items()),
    )

    pairs = unit_pairs(m, c, states)
    rank = pair_rank(pairs)
    checker.check(
        f'{name}: distinct unit-equation solutions and rank',
        all(u + v == 1 for u, v in pairs)
        and len(set(pairs)) == k
        and rank == fixture['rank'],
    )
    normalized = [(-u / v, 1 / v) for u, v in pairs]
    checker.check(
        f'{name}: sign normalization preserves pair rank',
        all(u + v == 1 for u, v in normalized) and pair_rank(normalized) == rank,
    )
    checker.check(
        f'{name}: source count bound supplies no contradiction',
        k <= 2 ** (8 * rank + 8),
    )

    support = prime_support(pairs)
    difference_primes = set()
    for i, (u, _) in enumerate(pairs):
        for v, _ in pairs[:i]:
            difference_primes.update(set(valuations(u - v)) - support)
    checker.check(
        f'{name}: exact prime leakage in pairwise differences',
        sorted(difference_primes) == fixture['difference_primes'],
    )
    escape_steps = []
    for u, v in pairs:
        z = u if u > 1 else v
        if not checker.check(f'{name}: inflation starts above one', z > 1):
            return
        start = z
        escaped_at = None
        for t in range(1, 9):
            z = 2 * z - 1
            checker.check(
                f'{name}: inflation formula and supported complement at {start}, step {t}',
                z == 1 + 2**t * (start - 1) and set(valuations(1 - z)) <= support,
            )
            if set(valuations(z)) - support:
                escaped_at = t
                break
        escape_steps.append(escaped_at)
    checker.check(
        f'{name}: every anchor loses fixed prime support',
        escape_steps == fixture['escape_steps'],
        str(escape_steps),
    )

    stats = set_statistics(states)
    s, p, energy = stats
    checker.check(
        f'{name}: exact sum/product/energy witnesses', stats == fixture['sets']
    )
    checker.check(f'{name}: no nontrivial product collision', energy == 2 * k * k - k)
    checker.check(
        f'{name}: coarse sum-product bound and failed strict upper bound',
        k**4 <= p * energy <= 8 * k.bit_length() * p * s * s,
    )
    checker.check(
        f'{name}: reflection preserves cardinalities and energy',
        set_statistics([abs(x) for x in states]) == stats,
    )
    print(
        f'{name}: k={k}, rank={rank}, sums/products/energy={stats}, escapes={escape_steps}'
    )


def main() -> int:
    """Run the finite diagnostics and propagate every failed obligation."""
    parser = evidence_parser(__doc__ or '', quick=False)
    parser.parse_args()
    fixtures = json.loads(
        (Path(__file__).parent / 'assets' / 'controls.json').read_text()
    )
    checker = Checker(quiet=True)
    names = [fixture['name'] for fixture in fixtures]
    expected_names = {
        'plus_one',
        'minus_one',
        'minus_five',
        'minus_seventeen',
        'five_thirteen',
        'five_seventeen',
        'negative_one',
        'negative_five',
        'negative_seventeen',
        'rational_seven',
        'rational_five',
        'rational_forty_seven',
        'cleared_forty_seven',
    }
    checker.check(
        'complete distinct control inventory',
        len(names) == len(expected_names) and set(names) == expected_names,
    )
    by_name = {fixture['name']: fixture for fixture in fixtures}
    for fixture in fixtures:
        check_fixture(checker, fixture)

    rational = [Fraction(x) for x in by_name['rational_forty_seven']['states']]
    cleared = [Fraction(x) for x in by_name['cleared_forty_seven']['states']]
    denominator = lcm(*(x.denominator for x in rational))
    checker.check(
        'primitive positive rational word above one and its literal integer scaling',
        denominator == 47
        and min(rational) > 1
        and cleared == [47 * x for x in rational],
    )
    integers = [x.numerator for x in cleared]
    checker.check(
        'cleared set has gcd one, consecutive coprimality, and no multiple of three',
        all(x.denominator == 1 for x in cleared)
        and gcd(*integers) == 1
        and all(
            gcd(x, integers[(i + 1) % len(integers)]) == 1
            for i, x in enumerate(integers)
        )
        and all(x % 3 for x in integers),
    )
    pairs = unit_pairs(3, 1, rational)
    support = prime_support(pairs)
    checker.check(
        'normalized unit pairs and set statistics survive denominator clearing',
        pairs == unit_pairs(3, 47, cleared)
        and set_statistics(rational) == set_statistics(cleared),
    )
    checker.check(
        'cross-difference support repair fails at prime seven',
        support == {2, 3, 5, 11, 13, 41, 47, 331}
        and pairs[0][0] - pairs[1][0] == Fraction(168, 47)
        and 7 in set(valuations(pairs[0][0] - pairs[1][0])) - support,
    )
    inflated = 2 * pairs[0][1] - 1
    checker.check(
        'first rational inflation introduces nineteen and twenty-three',
        inflated == Fraction(437, 47)
        and set(valuations(inflated)) - support == {19, 23},
    )
    for suffix in ['one', 'five', 'seventeen']:
        minus = by_name[f'minus_{suffix}']
        negative = by_name[f'negative_{suffix}']
        a = [Fraction(x) for x in minus['states']]
        b = [Fraction(x) for x in negative['states']]
        checker.check(
            f'negation transport is literal for {suffix}',
            b == [-x for x in a] and unit_pairs(3, -1, a) == unit_pairs(3, 1, b),
        )
    checker.check(
        'largest-prime increase on a literal positive integer step',
        3 * 31 + 1 == 2 * 47 and max(factor(47)) > max(factor(31)),
    )
    checker.check(
        'largest-prime decrease on a literal positive integer step',
        3 * 23 + 1 == 2 * 35 and max(factor(35)) < max(factor(23)),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
