#!/usr/bin/env python3
"""Exact logical and boundary checks for L688's tape horn partition.

The universal iff is kernel-carried by
`Collatz.L601.divStarTapeForm_iff_horns`.  The truth table below checks the
pointwise composition under its load-bearing localization fact:
H1 plus finite binary support implies DIV*.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path


def divstar_scales(bits: list[int]) -> list[Fraction]:
    """Compute divstar scales."""
    carry = 0
    ones = 0
    result: list[Fraction] = []
    for index, bit in enumerate(bits):
        carry = (3 if bit else 1) * carry + bit * 2**index
        ones += bit
        result.append(Fraction(3**ones + carry, 2 ** (index + 1)))
    return result


def parse_args() -> argparse.Namespace:
    """Compute parse args."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'output',
        nargs='?',
        type=Path,
        default=Path(__file__).with_name('output') / 'result.json',
        help='JSON result path (default: output/ beside this script)',
    )
    return parser.parse_args()


def main() -> int:
    """Run the evidence verification suite."""
    args = parse_args()
    rows = []
    excluded = []

    for divstar, h1, finite_support in itertools.product((False, True), repeat=3):
        localization = (not (h1 and finite_support)) or divstar
        if not localization:
            excluded.append(
                {
                    'DIV_star': divstar,
                    'H1': h1,
                    'finite_support': finite_support,
                    'reason': 'forbidden by H1 and finite support => DIV*',
                }
            )
            continue

        divergence_tape_clause = not (divstar and finite_support)
        tif_minimal_clause = not (h1 and finite_support)
        g2p_tape_clause = (not (divstar and finite_support)) or h1
        horn_conjunction = tif_minimal_clause and g2p_tape_clause
        if not (divergence_tape_clause == horn_conjunction):
            raise AssertionError(
                'check failed: divergence_tape_clause == horn_conjunction'
            )
        rows.append(
            {
                'DIV_star': divstar,
                'H1': h1,
                'finite_support': finite_support,
                'DivStarTapeForm_local': divergence_tape_clause,
                'TIF_min_local': tif_minimal_clause,
                'L528TapeForm_local': g2p_tape_clause,
            }
        )

    if not (len(rows) == 7):
        raise AssertionError('check failed: len(rows) == 7')
    if not (len(excluded) == 1):
        raise AssertionError('check failed: len(excluded) == 1')

    all_even = divstar_scales([0] * 48)
    all_ones = divstar_scales([1] * 48)
    if not (all_even[-1] == Fraction(1, 2**48)):
        raise AssertionError('check failed: all_even[-1] == Fraction(1, 2**48)')
    if not (all_ones[-1] > 10**8):
        raise AssertionError('check failed: all_ones[-1] > 10**8')

    result = {
        'arithmetic': 'exact Booleans, integers, and fractions',
        'scope': (
            'Exact propositional composition under the cited localization '
            'fact, plus finite boundary corroboration; the quantified iff is '
            'the named Lean declaration.'
        ),
        'admissible_truth_rows': rows,
        'localization_excluded_rows': excluded,
        'divstar_boundaries': {
            'all_even_at_48': f'{all_even[-1].numerator}/{all_even[-1].denominator}',
            'all_ones_at_48': f'{all_ones[-1].numerator}/{all_ones[-1].denominator}',
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(
        'PASS L688 horn composition:',
        len(rows),
        'admissible Boolean rows;',
        len(excluded),
        'row excluded by localization',
    )
    print('WROTE', args.output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
