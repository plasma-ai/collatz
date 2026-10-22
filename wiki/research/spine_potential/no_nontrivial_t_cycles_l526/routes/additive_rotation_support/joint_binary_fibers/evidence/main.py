"""Exact controls for joint binary fibers and marginal carry transfer.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/joint_binary_fibers/evidence/main.py

The full deterministic check takes a few seconds. It enumerates all subsets
of five fixed controls with at most seven states. Arithmetic is integer or
Fraction, and no files are written. It checks exact identities and scoped
counterexamples, not a uniform unit-forcing estimate or cycle exclusion.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    """Keep every mathematical obligation active under python -O."""
    if not condition:
        raise ValueError(message)


def rows(word: tuple[int, ...], points: tuple[int, ...]) -> tuple[int, ...]:
    """Evaluate the complete cyclic forcing, including its last row."""
    return tuple(
        2**exponent * points[(i + 1) % len(points)] - 3 * points[i]
        for i, exponent in enumerate(word)
    )


def numerator(word: tuple[int, ...]) -> int:
    """Compute the original positional numerator without normalized states."""
    value, scale = 0, 1
    for exponent in word:
        value = 3 * value + scale
        scale *= 2**exponent
    return value


def divide(word: tuple[int, ...], carry: tuple[int, ...]) -> tuple[int, ...]:
    """Remove one actual binary digit from the complete carry vector."""
    bits = tuple(c % 2 for c in carry)
    lifted = tuple(c - d for c, d in zip(carry, rows(word, bits), strict=True))
    require(all(c % 2 == 0 for c in lifted), 'carry division is not integral')
    return tuple(c // 2 for c in lifted)


def analyze(points: tuple[int, ...], word: tuple[int, ...]) -> dict:
    """Enumerate same-subset histories, then construct kernels from pair counts."""
    require(
        len(points) == len(word) and all(p > 0 and p % 2 for p in points),
        'positive odd control dimensions',
    )
    length, height = len(points), max(points).bit_length()
    masks = tuple(product((0, 1), repeat=length))
    quotients = [tuple(p >> h for p in points) for h in range(height + 1)]
    values = [
        tuple(sum(b * x for b, x in zip(mask, row, strict=True)) for mask in masks)
        for row in quotients
    ]
    counts = [Counter(row) for row in values]
    profiles = tuple(
        tuple(values[h][i] - 2 * values[h + 1][i] for h in range(height))
        for i in range(2**length)
    )
    profile_counts = Counter(profiles)
    recovered = Counter()
    for profile, multiplicity in profile_counts.items():
        recovered[sum(d << h for h, d in enumerate(profile))] += multiplicity
    require(recovered == counts[0], 'complete profile recombination')

    for i, profile in enumerate(profiles):
        carry = 0
        total = values[0][i]
        for h, digit_sum in enumerate(profile):
            next_carry, digit = divmod(carry + digit_sum, 2)
            require(digit == ((total >> h) & 1), 'aggregate carry digit')
            require(0 <= next_carry <= length, 'aggregate carry range')
            carry = next_carry
        require(carry == total >> height, 'aggregate carry terminal value')

    forcing = rows(word, points)
    carry = forcing
    for h in range(height):
        require(carry == rows(word, quotients[h]), 'actual integer recovery')
        carry = divide(word, carry)
        require(carry == rows(word, quotients[h + 1]), 'row carry transition')
    require(carry == (0,) * length, 'integer endpoint')

    norms = [Fraction(0)] * height
    distribution = {0: Fraction(1)}
    for h in reversed(range(height)):
        pairs = Counter(zip(values[h], values[h + 1], strict=True))
        row_sums: defaultdict[int, Fraction] = defaultdict(Fraction)
        column_sums: defaultdict[int, Fraction] = defaultdict(Fraction)
        output: defaultdict[int, Fraction] = defaultdict(Fraction)
        for (s, t), multiplicity in pairs.items():
            kernel = Fraction(multiplicity, counts[h + 1][t])
            require(0 <= s - 2 * t <= length, 'kernel displacement')
            row_sums[s] += kernel
            column_sums[t] += kernel
            output[s] += kernel * distribution[t]
        require(all(s == 1 for s in column_sums.values()), 'column stochasticity')
        require(
            dict(output) == {s: Fraction(n, 2**length) for s, n in counts[h].items()},
            'exact marginal propagation',
        )
        norms[h] = max(row_sums.values())
        require(
            norms[h] >= Fraction(len(counts[h + 1]), len(counts[h])),
            'support ratio lower bound',
        )
        if min(quotients[h + 1]) > 0:
            require(
                pairs[0, 0] == counts[h + 1][0] == 1 and norms[h] >= 1,
                'empty-subset obstruction to strict contraction',
            )
        distribution = output

    norm_product = prod(norms)
    require(
        norm_product >= Fraction(1, len(counts[0])) >= Fraction(1, 1 + sum(points)),
        'telescoping support bound',
    )
    require(max(distribution.values()) <= norm_product, 'valid operator upper bound')
    popcounts = [sum((point >> h) & 1 for point in points) for h in range(height)]
    independent = prod(Fraction(comb(n, n // 2), 2**n) for n in popcounts)
    return {
        'values': values,
        'counts': counts,
        'profiles': profiles,
        'profile_counts': profile_counts,
        'forcing': forcing,
        'norms': tuple(norms),
        'norm_product': norm_product,
        'independent': independent,
    }


def main() -> int:
    """Check every fixed domain and return the shared harness status."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    controls = (
        ((23, 35, 53, 5), (1, 1, 5, 2)),
        ((181, 301, 481, 751, 289, 463), (1, 1, 1, 3, 1, 3)),
        ((5, 7), (1, 2)),
        ((17, 25, 37, 55, 41, 61, 91), (1, 1, 1, 2, 1, 1, 4)),
        ((1,) * 6, (2,) * 6),
    )
    results = [analyze(points, word) for points, word in controls]
    checker.check(
        'complete profiles, integer carries and every exact marginal kernel',
        len(results) == 5,
    )
    checker.check(
        'all stated control forcing vectors, including every closing row',
        [r['forcing'] for r in results]
        == [(1, 1, 1, 77), (59,) * 6, (-1,) * 2, (-1,) * 7, (1,) * 6],
    )
    checker.check(
        'complete support and fiber counts for all fixed domains',
        [
            (
                len(r['counts'][0]),
                max(r['counts'][0].values()),
                len(r['profile_counts']),
                max(r['profile_counts'].values()),
            )
            for r in results
        ]
        == [
            (15, 2, 16, 1),
            (63, 2, 64, 1),
            (4, 1, 4, 1),
            (112, 3, 128, 1),
            (7, 20, 7, 20),
        ],
    )

    path = results[0]
    at_58 = Counter(
        profile
        for i, profile in enumerate(path['profiles'])
        if path['values'][0][i] == 58
    )
    expected_profiles = {(2, 2, 1, 0, 1, 1): 1, (2, 0, 2, 0, 1, 1): 1}
    checker.check(
        'both same-cardinality profiles at the pinned ordinary sum survive',
        at_58 == expected_profiles
        and sum(at_58.values()) == 2
        and max(at_58.values()) == 1,
    )
    checker.check(
        'independent digit maxima fail even for the near-unit integer path',
        path['independent'] == Fraction(9, 512) < Fraction(1, 16),
    )
    checker.check(
        'path norms and their complete product match the displayed values',
        path['norms'] == (1, 1, Fraction(1, 2), 1, Fraction(1, 2), Fraction(1, 2))
        and path['norm_product'] == Fraction(1, 8),
    )

    rational = results[1]
    points, word = controls[1]
    delta, rho = 2 ** sum(word) - 3 ** len(word), numerator(word)
    checker.check(
        'the rational control retains its original gcd and denominator',
        (delta, rho, gcd(delta, rho)) == (295, 905, 5)
        and Fraction(rho, delta) == Fraction(points[0], 59),
    )
    unit = (1,) * 6
    for _ in range(max(points).bit_length()):
        unit = divide(word, unit)
    checker.check(
        'unit-start carries do not extinguish with the scaled integer control',
        any(unit),
    )
    checker.check(
        'the exact marginal kernels can expand',
        rational['norms']
        == (
            1,
            1,
            2,
            1,
            1,
            Fraction(8, 5),
            1,
            Fraction(1, 2),
            Fraction(1, 2),
            Fraction(1, 2),
        )
        and rational['norm_product'] == Fraction(2, 5)
        and Fraction(max(rational['counts'][0].values()), 64) == Fraction(1, 32),
    )

    values, counts = rational['values'], rational['counts']
    triples = Counter(zip(values[4], values[5], values[6], strict=True))
    left = Counter(zip(values[4], values[5], strict=True))
    right = Counter(zip(values[5], values[6], strict=True))
    actual = Fraction(triples[28, 14, 7], counts[6][7])
    resampled = Fraction(left[28, 14] * right[14, 7], counts[5][14] * counts[6][7])
    checker.check(
        'same-subset and conditionally resampled histories differ',
        actual == Fraction(1, 2) and resampled == Fraction(1, 6),
    )
    checker.check(
        'signed-unit control also defeats generic contraction',
        results[3]['norms'][1] == 2 and results[3]['norm_product'] == Fraction(1, 4),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
