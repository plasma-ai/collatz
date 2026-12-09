#!/usr/bin/env python3
"""Exact finite/logical checks for L686 (L528 iff L528TapeForm).

The universal equivalence is the Lean declaration
`Collatz.L601.l528_iff_l528TapeForm`.  This driver checks the exact horn
truth-table substitution H1 = not H2, canonical seed residues, and the DIV*
boundary that excludes the finite-support seed zero.
"""

from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path


def shortcut_t(x: int) -> int:
    """Compute shortcut t."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def word_of(n: int, length: int) -> list[int]:
    """Compute word of."""
    bits: list[int] = []
    x = n
    for _ in range(length):
        bits.append(x % 2)
        x = shortcut_t(x)
    return bits


def seed_residues(bits: list[int]) -> list[int]:
    """Compute seed residues."""
    carry = 0
    ones = 0
    result: list[int] = []
    for index, bit in enumerate(bits):
        carry = (3 if bit else 1) * carry + bit * 2**index
        ones += bit
        modulus = 2 ** (index + 1)
        result.append((-carry * pow(pow(3, -1, modulus), ones, modulus)) % modulus)
    return result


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

    horn_rows = []
    for divergent, h2 in itertools.product((False, True), repeat=2):
        h1 = not h2
        orbit_clause = (not divergent) or (not h2)
        tape_clause_on_finite_seed = (not divergent) or h1
        if not (orbit_clause == tape_clause_on_finite_seed):
            raise AssertionError(
                'check failed: orbit_clause == tape_clause_on_finite_seed'
            )
        horn_rows.append(
            {
                'divergent': divergent,
                'H2': h2,
                'H1': h1,
                'orbit_L528_clause': orbit_clause,
                'tape_L528_clause': tape_clause_on_finite_seed,
            }
        )

    seeds = (0, 1, 2, 3, 7, 27, 703)
    residue_checks = 0
    for seed in seeds:
        bits = word_of(seed, 40)
        for index, residue in enumerate(seed_residues(bits)):
            if not (residue == seed % 2 ** (index + 1)):
                raise AssertionError('check failed: residue == seed % 2 ** (index + 1)')
            residue_checks += 1

    all_even = divstar_scales([0] * 48)
    all_ones = divstar_scales([1] * 48)
    if not (all_even == [Fraction(1, 2**n) for n in range(1, 49)]):
        raise AssertionError(
            'check failed: all_even == [Fraction(1, 2**n) for n in range(1, 49)]'
        )
    if not (all_ones[-1] > 10**8):
        raise AssertionError('check failed: all_ones[-1] > 10**8')

    result = {
        'arithmetic': 'exact Booleans, integers, and fractions',
        'scope': (
            'Finite and propositional content checks only; the unrestricted '
            'word/orbit equivalence is the cited Lean declaration.'
        ),
        'horn_partition_rows': horn_rows,
        'canonical_seed_residue_checks': residue_checks,
        'zero_seed_boundary': {
            'word': 'all even',
            'finite_support': True,
            'DIV_star': False,
            'scale_at_48': f'{all_even[-1].numerator}/{all_even[-1].denominator}',
        },
        'all_ones_boundary_scale_at_48': (
            f'{all_ones[-1].numerator}/{all_ones[-1].denominator}'
        ),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(
        'PASS L686 content checks:',
        len(horn_rows),
        'horn rows and',
        residue_checks,
        'seed-residue checks',
    )
    print('WROTE', args.output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
