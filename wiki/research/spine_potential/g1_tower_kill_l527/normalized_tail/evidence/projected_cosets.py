# evidence: entry
"""Exact finite value-coset repair for original-bank projected minors.

Run from the repository root with uv run --no-sync python -O and this path.
Uses python-flint and the shared projection builder, no external assets. The
full run takes about a minute or less; --quick retains only the smallest tests.
The driver checks explicit finite polynomials, complete gcds, lattice equality,
value characters, and basis covering bounds. It proves no cofinal size rate,
bank irrationality, or arbitrary-H1 selection theorem.
"""

from __future__ import annotations

import json
from pathlib import Path

import projected_minors as original
from util.projected_cosets import (
    Noise,
    noise_function,
    projections,
    require,
    value_coset,
)

from tools import Checker, evidence_parser


def direct_bank(a: int, eta: int, precision: int, noise: Noise) -> int:
    """Independent term-by-term modular evaluation for the prefix optimization."""
    modulus = 1 << precision
    total, exponent, j = 0, 0, 0
    while j + exponent < precision:
        total += (1 << (j + exponent)) * pow(a, -exponent, modulus)
        total %= modulus
        j += 1
        exponent += 1 + (j + 2) // 3 + noise(j)
    return -eta * pow(a, -1, modulus) * total % modulus


def main() -> int:
    """Run the declared finite domains and exact value-class controls."""
    parser = evidence_parser(__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    checker = Checker()
    reports = []
    # Full rank and a small mean index do not imply a useful value coset.
    # These are explicit integer-center lattices, not H1 orbit fixtures.
    for center in (1, 3):
        for exponent in (10, 40):
            precision = exponent + 8
            records = [
                (exponent, (0,), [1 << exponent, 0]),
                (precision, (1,), [-center, 1]),
            ]
            certificate = value_coset(checker, center, precision, records)
            coefficients = [int(c) for c in certificate['cone_coefficients']]
            require(
                checker,
                'positive integer control obeys its exact ceiling',
                (1 << certificate['cone_value'])
                <= center * sum(abs(c) for c in coefficients),
            )
            if center == 1:
                require(
                    checker,
                    'integer-one control supplies no positive margin',
                    not certificate['positive_margin']
                    and not certificate['cone_positive_margin'],
                )
    for name in ('thue', 'rand1'):
        for a in (3, 5):
            for eta in (-1, 1):
                for precision in (3, 8, 31, 101, 512, 1000):
                    bit = noise_function(name)
                    require(
                        checker,
                        'single-denominator bank equals direct series',
                        original.compatible_bank(a, eta, precision, bit)
                        == direct_bank(a, eta, precision, bit),
                    )
    # The two new orders extend the SAME first-column minor; no extrapolation.
    rate_cases = (6,) if args.quick else (12, 15, 18, 21, 24, 27, 30)
    for name in ('thue', 'rand1'):
        for n in rate_cases:
            _, _, _, records = projections(
                checker, n, noise_function(name), family='first'
            )
            value, columns, coefficients = records[0]
            norm = sum(abs(c) for c in coefficients)
            require(
                checker,
                'specified single minor has negative margin',
                (1 << value) < norm,
            )
            reports.append(
                {
                    'kind': 'single',
                    'noise': name,
                    'n': n,
                    'columns': columns,
                    'value': value,
                    'norm_bits': norm.bit_length(),
                }
            )
    # The recent-carry search runs every r through the full constant tail.
    deep_cases = (6,) if args.quick else (6, 9, 12)
    deep_count = 0
    for name in ('thue', 'rand1'):
        for n in deep_cases:
            for recent in range(1, 4 * (n - 1) + 1):
                h, _, _, records = projections(
                    checker, n, noise_function(name), recent=recent
                )
                deep_count += len(records)
                for value, _, coefficients in records:
                    require(
                        checker,
                        'deeper-carry minor is nonpositive',
                        (1 << value) <= sum(abs(c) for c in coefficients),
                    )
                    if recent == 4 * (n - 1):
                        require(
                            checker,
                            'full constant annihilation gives a monomial',
                            coefficients == [0] * h + [1],
                        )
    require(
        checker,
        'exact recent-carry coverage',
        deep_count == (240 if args.quick else 7680),
    )
    # Compare the complete family with a sparse, polynomial-size subfamily.
    for name in ('thue', 'rand1'):
        for family, orders in (
            ('all', (6,) if args.quick else (6, 9, 12)),
            ('exchange', (6,) if args.quick else (6, 9, 12, 18, 24)),
        ):
            for n in orders:
                _, bank, precision, records = projections(
                    checker, n, noise_function(name), family=family
                )
                certificate = value_coset(checker, bank, precision, records)
                require(
                    checker,
                    'joint value coset has a positive primitive margin',
                    certificate['positive_margin'],
                )
                require(
                    checker,
                    'entire basis gives a positive covering bound',
                    certificate['positive_cover_margin'],
                )
                require(
                    checker,
                    'positive-coefficient polynomial has positive primitive margin',
                    certificate['cone_positive_margin'],
                )
                reports.append(
                    dict(
                        kind='coset',
                        noise=name,
                        n=n,
                        family=family,
                        a=3,
                        eta=1,
                        **certificate,
                    )
                )
    # The minimal sliding family is a genuine negative comparison.
    for n in (6,) if args.quick else (6, 9, 12):
        _, bank, precision, records = projections(
            checker, n, noise_function('thue'), family='sliding'
        )
        certificate = value_coset(checker, bank, precision, records)
        require(
            checker,
            'sliding-family tested reduction is not positive',
            not certificate['positive_margin'],
        )
        reports.append(
            dict(
                kind='coset',
                noise='thue',
                n=n,
                family='sliding',
                a=3,
                eta=1,
                **certificate,
            )
        )
    # Both sign and multiplier controls rebuild their actual polynomials.
    for a, eta in ((3, -1), (5, 1)):
        for n in (6,) if args.quick else (6, 9, 12):
            _, bank, precision, records = projections(
                checker, n, noise_function('thue'), a=a, eta=eta
            )
            certificate = value_coset(checker, bank, precision, records, a=a)
            require(
                checker,
                'control has a finite positive primitive margin',
                certificate['positive_margin'],
            )
            if eta == -1:
                _, _, _, positive = projections(checker, n, noise_function('thue'))
                require(
                    checker,
                    'sign control preserves every minor norm and value',
                    [(r[0], sum(abs(c) for c in r[2])) for r in records]
                    == [(r[0], sum(abs(c) for c in r[2])) for r in positive],
                )
            reports.append(
                dict(
                    kind='coset',
                    noise='thue',
                    n=n,
                    family='all',
                    a=a,
                    eta=eta,
                    **certificate,
                )
            )
    if args.output:
        args.output.write_text(json.dumps(reports, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
