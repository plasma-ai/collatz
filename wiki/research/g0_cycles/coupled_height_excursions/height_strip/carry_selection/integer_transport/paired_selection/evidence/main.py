"""Exact unit-return, paired-correction, and finite count evidence.

Run from the repository root with uv run --no-sync python -O followed by
this path. Integer and Fraction arithmetic checks the explicit unit
counterexamples, all 107 targets in five occupied strips, bounded complete
complement languages, and 25 retained residue-count inputs. No discovery
search or external file is needed. --quick has the same scope. These are
author checks, not a universal ordinary-source selection theorem.
"""
from pathlib import Path
import contextlib
import runpy
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    here = Path(__file__).resolve().parent
    out = here / 'output'
    out.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    with (out / 'checks.txt').open('w') as log:
        for name in ('unit_returns', 'paired', 'counts'):
            try:
                with contextlib.redirect_stdout(log):
                    runpy.run_path(str(here / 'util' / (name + '.py')), run_name='__main__')
            except Exception as exc:
                checker.check(name, False, str(exc))
                return checker.finish()
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
