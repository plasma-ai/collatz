"""Exact evidence for graded prefix profiles and signed growing auxiliaries.

Run from the repository root with uv run --no-sync python <this path>.
Checks the retained literal inputs directly, then reconstructs consecutive
renewal at M=27..71 and three residue profiles at M=27..94 on two specified
words. It checks signed integer controls, all triples of F_3^3 evaluation
vectors, 512 anchors of each of eight critical shifts, exact polynomial
orders on dyadic balls, 64 degree-release spaces and 80 growing products.
Arithmetic is exact integer/rational, with single-threaded python-flint.
The eight helper programs use the maintained full-coefficient construction
at the sibling evidence directory; every path is relative to this file.
Required witnesses are assets/witnesses.json. All generated files are rebuilt
under ignored output/ before consumption. Expected runtime: several minutes.
These finite tests establish no universal H1 supplier and no independent
verification tier. All failure guards remain active under python -O.
"""

from __future__ import annotations

import contextlib
import importlib
import json
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    witness = importlib.import_module('util.witness_checks')
    checker.check(
        'ten literal base witnesses and three odd-content source spaces',
        witness.main() == (10, 3),
    )
    modules = [
        'renewal',
        'residue_cover',
        'controls',
        'profile_walk',
        'degree_release',
        'ball_precision',
        'factorial_lift',
        'optimal_profile',
    ]
    for name in modules:
        module = importlib.import_module('util.' + name)
        with (output / (name + '.txt')).open('w') as log:
            with contextlib.redirect_stdout(log):
                module.main()
        print('Reconstructed and checked:', name, flush=True)
    profiles = json.loads((output / 'optimal_profile.json').read_text())
    checker.check(
        'both complete original-prefix walks',
        len(profiles['walks']) == 2
        and all(
            [r['M'] for r in w['rows']] == list(range(27, 95))
            for w in profiles['walks']
        ),
    )
    for walk in profiles['walks']:
        gains = [
            min(Fraction(s['gain']) for s in row['profiles']) for row in walk['rows']
        ]
        first = next(row['M'] for row, gain in zip(walk['rows'], gains) if gain > 1)
        decreases = sum(b < a for a, b in zip(gains, gains[1:]))
        expected = (33, 22, -5) if walk['name'] == 'tm' else (44, 31, -8)
        lower = Fraction(2) ** expected[2]
        checker.check(
            'published profile bounds: ' + walk['name'],
            (first, decreases) == expected[:2]
            and lower < gains[0] < 2 * lower
            and 2**34 < gains[-1] < 2**35,
        )
    release = json.loads((output / 'degree_release.json').read_text())
    checker.check('finite degree-release domain', len(release['trials']) == 64)
    products = json.loads((output / 'factorial_lift.json').read_text())
    checker.check(
        'signed product domain',
        len(products['cases']) == 10
        and all(len(c['products']) == 8 for c in products['cases']),
    )
    bank28 = next(c for c in products['cases'] if c['bank'] == 28)
    pos, neg = bank28['products'][:2]
    checker.check(
        'large gain retains its actual bank root',
        pos['image_content'] == '5'
        and 2**7 < Fraction(pos['gain']) < 2**8
        and Fraction(neg['gain']) < 1,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
