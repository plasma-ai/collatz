"""Replay exact boundary-carry, pole-shadow and maximum-return evidence.

From the repository root:
    uv run --no-sync python -O \
      wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/boundary_carries/evidence/main.py

Full scope: the retained 22 empty complementary faces and their natural,
one-transfer and complete G241 tests; boundary reconstruction, digit and
full-modulus failures, relation-lattice and norm checks; all 55674 declared
dominating-pole cases; four complete maximum faces; 24 complete finite
boundary graphs, nine with a separate Python pruning check; the native
controls and all 1728 stated seed walks; 22 complete source-current graphs,
30 exact pole-eight mixture certificates, two complete pole-four separators
and the complete nonbinary guard; sixteen complete nearest-power rounding
boxes and widened-box certificates, the binary quadratic peak certificate,
and exact failures of peak extraction and its nonbinary extension.
Assets resolve beside this file.

Arithmetic is exact Python integers, fractions and SymPy, plus bounded
unsigned 64-bit C++ graph arithmetic. A C++17 compiler is required. The
embedded graph source is rebuilt on every run; every graph escape rank or
cyclic-basin edge is audited. The declared inputs keep all C++ values below
2^64. Output goes only to ignored output/. The run is single threaded,
uses less than 1 GiB and normally takes under a minute. There is no quick
mode. Finite checks do not prove the general algebraic claims or L526.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path
from time import perf_counter

sys.dont_write_bytecode = True

from tools import Checker, evidence_parser
from util import boundary, literal_mixtures, pole_graphs, rounding_peaks, source_currents


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--quiet', action='store_true')
    args = parser.parse_args()
    checker = Checker(quiet=args.quiet)
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    started = perf_counter()
    results = {}
    for name, module in (('fixed_count_boundaries', boundary),
                         ('pole_and_maximum_graphs', pole_graphs),
                         ('source_currents', source_currents),
                         ('literal_mixtures', literal_mixtures),
                         ('rounding_and_peaks', rounding_peaks)):
        try:
            module.CHECKS = 0
            stream = io.StringIO()
            with contextlib.redirect_stdout(stream):
                module.main()
            results[name] = json.loads(stream.getvalue())
            checker.check(name, True)
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
    results['elapsed_seconds'] = perf_counter() - started
    (output / 'checks.json').write_text(json.dumps(results, indent=2) + '\n')
    if not args.quiet:
        print(json.dumps(results))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
