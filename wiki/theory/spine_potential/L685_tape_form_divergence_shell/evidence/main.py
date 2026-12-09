#!/usr/bin/env python3
"""Exact finite content checks for L685 (L529 iff DivStarTapeForm).

The universal equivalence is kernel-carried by
`Collatz.L601.l529_iff_divStarTapeForm`.  This driver checks its seed
recurrence face and two DIV* boundary words with exact arithmetic.
"""

from __future__ import annotations

import argparse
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
        inv = pow(3, -1, modulus)
        result.append((-carry * pow(inv, ones, modulus)) % modulus)
    return result


def divstar_scales(bits: list[int]) -> list[Fraction]:
    """Return P_N(1+S_N)=(3^O_N+C_N)/2^N for nonempty prefixes."""
    carry = 0
    ones = 0
    scales: list[Fraction] = []
    for index, bit in enumerate(bits):
        carry = (3 if bit else 1) * carry + bit * 2**index
        ones += bit
        scales.append(Fraction(3**ones + carry, 2 ** (index + 1)))
    return scales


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
    seeds = (0, 1, 2, 3, 6, 7, 27, 703, 12345)
    recurrence_checks = 0

    for seed in seeds:
        bits = word_of(seed, 50)
        residues = seed_residues(bits)
        if not (
            all(
                residue == seed % 2 ** (index + 1)
                for index, residue in enumerate(residues)
            )
        ):
            raise AssertionError(
                'check failed: all( residue == seed % 2 ** (index + 1) for index, residue in enumerate(residues) )'
            )
        tail_residues = seed_residues(bits[1:])
        tail_seed = shortcut_t(seed)
        for index, residue in enumerate(tail_residues):
            if not (residue == tail_seed % 2 ** (index + 1)):
                raise AssertionError(
                    'check failed: residue == tail_seed % 2 ** (index + 1)'
                )
            recurrence_checks += 1

    all_even = divstar_scales([0] * 48)
    all_ones = divstar_scales([1] * 48)
    if not (all_even == [Fraction(1, 2**n) for n in range(1, 49)]):
        raise AssertionError(
            'check failed: all_even == [Fraction(1, 2**n) for n in range(1, 49)]'
        )
    if not (all(all_even[index + 1] < all_even[index] for index in range(47))):
        raise AssertionError(
            'check failed: all(all_even[index + 1] < all_even[index] for index in range(47))'
        )
    if not (all(all_ones[index + 1] > all_ones[index] for index in range(47))):
        raise AssertionError(
            'check failed: all(all_ones[index + 1] > all_ones[index] for index in range(47))'
        )
    if not (all_ones[-1] > 10**8):
        raise AssertionError('check failed: all_ones[-1] > 10**8')

    result = {
        'arithmetic': 'exact Python integers and fractions',
        'scope': (
            'Finite recurrence and boundary corroboration only; the universal '
            'equivalence is the cited Lean declaration.'
        ),
        'seed_recurrence': {
            'seeds': list(seeds),
            'prefix_length': 50,
            'tail_prefix_checks': recurrence_checks,
            'identity': 'nu(tail w)=T(nu(w)) on finite residue faces',
        },
        'divstar_boundaries': {
            'all_even_scale_at_48': {
                'numerator': all_even[-1].numerator,
                'denominator': all_even[-1].denominator,
            },
            'all_ones_scale_at_48': {
                'numerator': all_ones[-1].numerator,
                'denominator': all_ones[-1].denominator,
            },
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(
        'PASS L685 content checks:',
        recurrence_checks,
        'tail-residue identities and two exact DIV* boundaries',
    )
    print('WROTE', args.output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
