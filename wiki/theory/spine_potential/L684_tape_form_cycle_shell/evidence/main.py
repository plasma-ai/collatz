#!/usr/bin/env python3
"""Finite exact corroboration for L684's tape-form cycle-shell equivalence.

The equivalence itself is the Lean declaration
`Collatz.L601.l526_iff_l526TapeForm`; this program does not prove that
universal theorem.  It exhausts every binary word of periods 1 through 16,
solves the exact cylinder equation, and checks that the only positive
integral seeds found are 1 and 2 and that every admitting word is the actual
parity word of its seed.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def shortcut_t(x: int) -> int:
    """Compute shortcut t."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def word_of(n: int, length: int) -> tuple[int, ...]:
    """Compute word of."""
    bits: list[int] = []
    x = n
    for _ in range(length):
        bits.append(x % 2)
        x = shortcut_t(x)
    return tuple(bits)


def carry_and_ones(bits: tuple[int, ...]) -> tuple[int, int]:
    """Compute carry and ones."""
    carry = 0
    ones = 0
    for index, bit in enumerate(bits):
        carry = (3 if bit else 1) * carry + bit * 2**index
        ones += bit
    return carry, ones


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
    period_cap = 16
    found: dict[int, list[tuple[int, tuple[int, ...]]]] = {}
    words_checked = 0

    for period in range(1, period_cap + 1):
        for mask in range(2**period):
            words_checked += 1
            bits = tuple((mask >> index) & 1 for index in range(period))
            carry, ones = carry_and_ones(bits)
            denominator = 2**period - 3**ones
            if denominator <= 0 or carry % denominator != 0:
                continue
            seed = carry // denominator
            if seed >= 1:
                found.setdefault(seed, []).append((period, bits))

    if not (set(found) == {1, 2}):
        raise AssertionError('check failed: set(found) == {1, 2}')
    mismatches = [
        (seed, period, bits)
        for seed, rows in found.items()
        for period, bits in rows
        if bits != word_of(seed, period)
    ]
    if mismatches:
        raise AssertionError('check failed: not mismatches')
    if not (word_of(1, 8) == (1, 0) * 4):
        raise AssertionError('check failed: word_of(1, 8) == (1, 0) * 4')
    if not (word_of(2, 8) == (0, 1) * 4):
        raise AssertionError('check failed: word_of(2, 8) == (0, 1) * 4')

    result = {
        'arithmetic': 'exact Python integers',
        'scope': (
            'Exhaustive for binary words of periods 1..16 only; the universal '
            'equivalence is the cited Lean declaration.'
        ),
        'period_cap': period_cap,
        'words_checked': words_checked,
        'positive_integral_seeds': sorted(found),
        'admitting_word_count': sum(len(rows) for rows in found.values()),
        'parity_word_mismatches': len(mismatches),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(
        'PASS L684 finite cycle census:',
        words_checked,
        'words; seeds',
        sorted(found),
    )
    print('WROTE', args.output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
