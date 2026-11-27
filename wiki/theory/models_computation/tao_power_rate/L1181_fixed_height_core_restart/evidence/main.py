"""Check fixed-height restart identities and finite actual-core certificates.

Full runtime is about one minute, using only Python integers and the shared
tools harness. Default: all six fixed-height bands and 59 all-twist pairs.
Quick: M=10,20 for both certificates, with all small exact identity tests.
The seven finite apex bands are checked in either mode. Bounds apply only to
the listed parameters; no asymptotic rate is inferred. See finite_bounds.md
for the integer enclosure proof. No cached output is read.
"""
from __future__ import annotations

import math
from fractions import Fraction

from util.apices import scan
from util.enclosures import finite_bound
from util.fibers import exact_checks, family
from util.twists import all_twist_bound, direct_word_checks

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    counts = exact_checks()
    checker.check(
        'cut bijections, reverse phases and dyadic gauges',
        counts
        == {
            'crossing_histograms': 660,
            'crossing_words': 16388,
            'reverse_word_phases': 3069,
            'gauge_identities': 4080,
            'floating_brute_coefficients': 165,
        },
    )
    direct = direct_word_checks()
    checker.check(
        'forward enclosures versus direct word sums',
        direct
        == {
            'integer_coefficient_enclosure_comparisons': 228,
            'directly_enumerated_words': 10036,
        },
    )
    Ms = [10, 20] if args.quick else [10, 20, 40, 80, 160, 320]
    fixed_count = twist_count = 0
    for M in Ms:
        bound = finite_bound(M)
        fixed_count += len(bound['rows'])
        checker.check(
            f'M={M}: full fixed-height band below 2^(-floor(L/4))',
            all(r['below_2_to_minus_floor_L4'] for r in bound['rows']),
        )
        print(
            f'M={M}: fixed-height band {bound["depth_band"]}, '
            f'upper {bound["certified_upper_display"]:.9g}',
            flush=True,
        )
        f = family(M)
        L, H, k = f['L'], f['H'], f['k']
        center = Fraction(L) - Fraction(k * (L - 1), H - 1)
        low = max(1, math.ceil(center - Fraction(3, 100) * L))
        high = min(L, f['h'], math.floor(center + Fraction(3, 100) * L))
        depths = (
            list(range(low, high + 1))
            if M <= 80
            else sorted({low, round(center), high})
        )
        rows = [all_twist_bound(M, r) for r in depths]
        twist_count += len(rows)
        checker.check(
            f'M={M}: declared all-twist set below 2^(-floor(r/8))',
            all(
                Fraction(
                    int(r['certified_upper_numerator']),
                    int(r['certified_upper_denominator']),
                )
                < Fraction(1, 1 << (r['r'] // 8))
                for r in rows
            ),
        )
        largest_twist_bound = max(r['certified_upper_display'] for r in rows)
        print(
            f'M={M}: {len(rows)} all-twist depths, upper {largest_twist_bound:.9g}',
            flush=True,
        )
    checker.check('fixed-height coverage', fixed_count == (10 if args.quick else 225))
    checker.check('all-twist coverage', twist_count == (10 if args.quick else 59))
    expected = {
        10: (357, 1, 0, 0),
        20: (949, 6, 7, 7),
        30: (1797, 12, 2, 2),
        40: (2762, 18, 3, 3),
        60: (5030, 27, 10, 10),
        80: (7829, 47, 6, 6),
        100: (11218, 89, 7, 7),
    }
    for M, target in expected.items():
        row = scan(M)
        observed = tuple(
            row[x]
            for x in (
                'points',
                'apices',
                'max_triangle_depth_floor',
                'max_remaining_top',
            )
        )
        checker.check(f'M={M}: exact paired-apex band census', observed == target)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
