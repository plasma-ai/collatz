#!/usr/bin/env python3
"""Exact propositional composition check for L689.

The universal equivalences are kernel-carried by
`Collatz.L601.collatzConjectureC_iff_tape_forms` and
`Collatz.L601.collatzConjectureC_iff_tape_forms_split`.  This driver
exhausts all truth assignments to the three L315 shell kills and checks both
substitutions.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path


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

    for g0, g1, g2p in itertools.product((False, True), repeat=3):
        # The held iff components, represented extensionally.
        collatz_conjecture = g0 and g1 and g2p
        l526_tape_form = g0
        tif_minimal = g1
        l528_tape_form = g2p
        divstar_tape_form = g1 and g2p

        two_factor_form = l526_tape_form and divstar_tape_form
        split_form = l526_tape_form and tif_minimal and l528_tape_form
        if not (collatz_conjecture == two_factor_form):
            raise AssertionError('check failed: collatz_conjecture == two_factor_form')
        if not (collatz_conjecture == split_form):
            raise AssertionError('check failed: collatz_conjecture == split_form')
        rows.append(
            {
                'L526': g0,
                'L527': g1,
                'L528': g2p,
                'CollatzConjectureC': collatz_conjecture,
                'L526TapeForm_and_DivStarTapeForm': two_factor_form,
                'L526TapeForm_and_TIFmin_and_L528TapeForm': split_form,
            }
        )

    if not (len(rows) == 8):
        raise AssertionError('check failed: len(rows) == 8')
    if not (sum(row['CollatzConjectureC'] for row in rows) == 1):
        raise AssertionError(
            'check failed: sum(row["CollatzConjectureC"] for row in rows) == 1'
        )

    result = {
        'arithmetic': 'exact exhaustive Boolean composition',
        'scope': (
            'Checks only the propositional substitution of the held iff '
            'components; the mathematical iff components and charter '
            'decomposition are the cited Lean declarations.'
        ),
        'assignments_checked': len(rows),
        'rows': rows,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print('PASS L689 composition: all', len(rows), 'shell truth assignments')
    print('WROTE', args.output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
