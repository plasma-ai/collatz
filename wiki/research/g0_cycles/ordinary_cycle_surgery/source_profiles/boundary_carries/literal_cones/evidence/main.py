"""Replay the pole-five consumer and complete source-module counterexamples.

From the repository root:
    uv run --no-sync python -O \
      wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/literal_cones/evidence/main.py

The full check reconstructs thirty native pole-five mixtures, three complete
prefix-box separators, the rational-source mask and smoothing guard; four
complete admitted ternary separators, five alphabet-four repairs, localized
coefficient identities, integer return seams and two unrestricted spectral
joins covering all positive words in their stated cells. Native controls keep
their actual forcing and sign. Arithmetic uses Python integers and fractions.
The helpers need only the standard library; this entry point also uses the
repository Checker. No optimizer, CAS, compiler, cached output or private
path is consumed. Single threaded, below 2 GiB, normally under two minutes.
No quick mode. The finite results do not prove an ordinary source supplier,
nonbinary coverage or L526; the written proof supplies the general consumer.
"""

from __future__ import annotations

import contextlib
import io
import sys
from time import perf_counter

sys.dont_write_bytecode = True

from tools import Checker, evidence_parser
from util import literal_cones, source_modules


def main():
    args = evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=getattr(args, 'quiet', False))
    started = perf_counter()
    for name, module, expected in (
        ('pole_five', literal_cones, 29189),
        ('source_modules', source_modules, 6454),
    ):
        stream = io.StringIO()
        try:
            with contextlib.redirect_stdout(stream):
                module.main()
            checker.check(name, literal_cones.CHECKS == expected,
                          f'{literal_cones.CHECKS} active exact obligations')
            print(stream.getvalue().strip())
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
    print(f'elapsed seconds: {perf_counter()-started:.1f}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
