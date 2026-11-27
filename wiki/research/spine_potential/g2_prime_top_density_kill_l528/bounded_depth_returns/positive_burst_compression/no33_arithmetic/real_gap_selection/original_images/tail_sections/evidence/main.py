"""Exact evidence for terminal-character sections of full profile lattices.

Full coverage: 66 retained integral useful rows and six symbolic descent rows;
22,720 formal first-jet basis vectors over every order-2,3,4 local word;
2,048 complete order-four long-jet scalar ideals and eight repair cells;
four saturated character ideals; reconstructed zero-slack mixed controls at
n=35,40 and Gaussian edge controls at n=2,4,8,16. All arithmetic is exact,
using python-flint and the corpus complete-original evaluator. No files are
written. Run: uv run --no-sync python <this path>. Typical full runtime is
several minutes with one thread and under 2 GiB. --quick skips only the
2,048-case scalar-ideal census. Neither mode proves a uniform lift bound or
ordinary-source coverage. Every failed obligation fails also under python -O.
"""

from __future__ import annotations

import sys
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from checks import (
    character_ideals,
    descent_checks,
    edge_checks,
    mixed_zero_checks,
    witness_checks,
)
from formal import identity_checks, scalar_checks


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    checks = [
        ('complete retained originals and native prices', witness_checks),
        ('saturated character ideals and full lift bounds', character_ideals),
        ('general symbolic zero-image descent fixtures', descent_checks),
        ('zero-slack mixed zero-original controls', mixed_zero_checks),
        ('paid Gaussian edge escape', edge_checks),
        ('all small-word formal first-jet characters', identity_checks),
        (
            'long-jet scalar ideals'
            + (' (eight cells only)' if args.quick else ' (complete census)'),
            lambda: scalar_checks(args.quick),
        ),
    ]
    for label, check in checks:
        try:
            check()
        except Exception as exc:
            checker.check(label, False)
            print(f'{type(exc).__name__}: {exc}', flush=True)
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
