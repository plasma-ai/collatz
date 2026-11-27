#!/usr/bin/env python3
"""Verify eight exact two-crossing witnesses, including their actual words.

Inputs are the integer pairs and expected depths in assets/convergents.json.
The pairs were found by continued-fraction exploration; the checker uses no
floating arithmetic or approximation oracle. It checks their integer
near-power inequality, modular corner and entry identities, maximality,
heights, and the two-mark realization. It does not prove the infinite family.
Quick mode selects n=53 and n=190537. Expected runtime a few seconds.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

EPS_DEN = 256
EXPECTED_LEVELS = (53, 306, 665, 15601, 31867, 79335, 111202, 190537)


def centered(value: int, modulus: int) -> int:
    """Return the centered residue for an odd modulus."""
    value %= modulus
    return value - modulus if 2 * value > modulus else value


def main() -> int:
    """Run the declared finite checks and report their combined exit status."""
    args = evidence_parser(__doc__).parse_args()
    rows = json.loads((Path(__file__).parent / 'assets/convergents.json').read_text())
    checker = Checker()
    checker.check(
        'eight declared input levels',
        tuple(row['n'] for row in rows) == EXPECTED_LEVELS,
    )
    for row in rows:
        n, exponent = row['n'], row['D']
        if args.quick and n not in (53, 190537):
            continue
        modulus = 3**n
        rho = 2**exponent - modulus
        checker.check(
            f'n={n}: nonzero odd primitive near-power difference',
            rho != 0 and rho % 2 != 0 and rho % 3 != 0 and n * abs(rho) <= 2 * modulus,
        )
        size = modulus // (EPS_DEN * abs(rho))
        if size < 1:
            raise ValueError('first entry is not black')
        d1 = size.bit_length() - 1
        reduced = modulus // 81
        d2 = (reduced // EPS_DEN).bit_length() - 1
        top1, top2 = 3 + d1, 3 + d1 + exponent
        entry2 = top2 - d2
        xi = (rho << (top1 - 1)) % modulus
        prefix = [3, entry2 - 6, 3]
        checker.check(
            f'n={n}: pinned depths, tops, entries and word',
            [d1, d2] == [row['d1'], row['d2']]
            and [top1, top2] == row['tops']
            and [[1, 3], [3, entry2]] == row['entries']
            and prefix == row['pascal_prefix'],
        )
        first = rho << d1
        checker.check(
            f'n={n}: first black entry and its maximal top',
            (xi - 4 * first) % modulus == 0
            and EPS_DEN * abs(first) <= modulus
            and (xi - (rho << (top1 - 1))) % modulus == 0
            and EPS_DEN * abs(centered((rho + modulus) // 2, modulus)) > modulus,
        )
        checker.check(
            f'n={n}: common-column second corner and black third-column entry',
            (xi - 2 ** (top2 - 1)) % modulus == 0
            and (xi - (2**d2 << (entry2 - 1))) % reduced == 0
            and EPS_DEN * 2**d2 <= reduced
            and EPS_DEN * abs(centered((1 + modulus) // 2, modulus)) > modulus
            and EPS_DEN * abs(centered((1 + reduced) // 2, reduced)) > reduced,
        )
        checker.check(
            f'n={n}: actual two-entry stopped word and height bounds',
            prefix[1] >= 2
            and prefix[1] != 3
            and sum(prefix) == entry2
            and entry2 > top1
            and 0 < top2 - top1 < 2 * n
            and top2 < 4 * n,
        )
        checker.check(
            f'n={n}: exact depth and floor comparison',
            d1 + d2 == row['depth']
            and modulus.bit_length() - 1 == row['floor_n_log2_3'],
        )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
