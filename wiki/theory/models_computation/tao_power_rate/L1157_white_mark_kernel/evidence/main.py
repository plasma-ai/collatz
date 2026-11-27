#!/usr/bin/env python3
"""Check the exact white-point dynamic program and retained sample enclosures.

Twenty small cases are independently enumerated: n=4,5,6,7,8, xi=1,2,5,31,
height 16 and epsilon=1/16. Full mode also recomputes all 34 integer
enclosures in assets/weighted_samples.json, at levels 40 through 640.
Quick mode keeps the 20 enumerations and the six level-40 samples.
Only these finite cases are checked, never all frequencies or an
asymptotic exponential estimate. Integer arithmetic; expected runtime
under a minute in full mode.
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

from tools import Checker, evidence_parser


def enclosure(n: int, xi: int, height: int, eps_den: int) -> tuple[int, int, int, int]:
    """Return lower and upper numerators, denominator exponent and tail numerator."""
    if n < 2 or xi % 3 == 0 or height < 2 * (n // 2) or eps_den < 3:
        raise ValueError('invalid level, frequency, cutoff or epsilon')
    pairs = n // 2
    old = [0] * (height + 1)
    old[0] = 1
    modulus = 3**n
    for _ in range(pairs):
        new = [0] * (height + 1)
        prefix = second_prefix = 0
        residue = 2 * xi % modulus
        for y in range(height + 1):
            if y >= 2:
                prefix += old[y - 2]
                second_prefix += prefix
                new[y] = 2 * second_prefix
                if y >= 3 and min(residue, modulus - residue) * eps_den > modulus:
                    new[y] -= 2 * old[y - 3]
                if new[y] < 0:
                    raise ArithmeticError('negative weighted probability')
            residue = (residue + (modulus if residue & 1 else 0)) // 2
        old = new
        modulus //= 9
    lower = sum(value << (height - y) for y, value in enumerate(old))
    tail = sum(math.comb(height, k) for k in range(2 * pairs))
    denominator_exponent = height + pairs
    upper = lower + (tail << pairs)
    if not 0 < lower <= upper <= 2**denominator_exponent:
        raise ArithmeticError('invalid dyadic probability interval')
    return lower, upper, denominator_exponent, tail


def enumerate_words(n: int, xi: int, height: int, eps_den: int) -> int:
    """Independent finite sum, with no prefix-sum recurrence."""
    pairs = n // 2
    total = 0

    def visit(j: int, y: int, white: int, coefficient: int) -> None:
        nonlocal total
        if j == pairs:
            total += coefficient << (height + pairs - y - white)
            return
        modulus = 3 ** (n - 2 * j)
        for b in range(2, height - y - 2 * (pairs - j - 1) + 1):
            newheight = y + b
            residue = xi * pow(2, 1 - newheight, modulus) % modulus
            is_white = b == 3 and min(residue, modulus - residue) * eps_den > modulus
            visit(j + 1, newheight, white + is_white, coefficient * (b - 1))

    visit(0, 0, 0, 1)
    return total


def main() -> int:
    """Run the declared finite checks and report their combined exit status."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    for n in (4, 5, 6, 7, 8):
        for xi in (1, 2, 5, 31):
            lower, _, _, _ = enclosure(n, xi, 16, 16)
            checker.check(
                f'n={n}, xi={xi}: exhaustive retained-word numerator',
                lower == enumerate_words(n, xi, 16, 16),
            )
    samples = json.loads(
        (Path(__file__).parent / 'assets/weighted_samples.json').read_text()
    )
    ordinary_labels = {'one'} | {
        f'power_offset_{offset}' for offset in (-16, -8, 0, 8, 16)
    }
    expected_domain = {
        (n, label) for n in (40, 80, 160, 320, 640) for label in ordinary_labels
    } | {(n, f'beam_penalty_{penalty}') for n in (80, 160) for penalty in (4, 8)}
    checker.check(
        'complete sample domain, without duplicate rows',
        len(samples) == 34
        and {(row['n'], row['label']) for row in samples} == expected_domain,
    )
    checked_by_level = {}
    for row in samples:
        n, xi, height = row['n'], int(row['xi']), row['height']
        label = row['label']
        if args.quick and n != 40:
            continue
        checker.check(
            f'n={n}, {label}: stated cutoff and primitive frequency',
            height == 4 * n + 32 and row['qeps'] == 256 and xi % 3 != 0,
        )
        if label == 'one':
            checker.check(f'n={n}: frequency one', xi == 1)
        elif label.startswith('power_offset_'):
            offset = int(label.removeprefix('power_offset_'))
            modulus = 3**n
            power = modulus.bit_length() - 1 + offset
            checker.check(
                f'n={n}, {label}: exact power frequency',
                xi == pow(2, power, modulus),
            )
        got = enclosure(n, xi, height, row['qeps'])
        wanted = (
            int(row['lower_numerator']),
            int(row['upper_numerator']),
            row['denominator_power_two'],
            int(row['tail_numerator']),
        )
        checker.check(f'n={n}, {label}: exact dyadic enclosure', got == wanted)
        checker.check(
            f'n={n}, {label}: tail denominator',
            row['tail_denominator_power_two'] == height,
        )
        checked_by_level.setdefault(n, []).append((got[1], label))
    for n, rows in checked_by_level.items():
        checker.check(
            f'n={n}: sample maximum occurs at offset -8',
            max(rows)[1] == 'power_offset_-8',
        )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
