"""Replay all ten exact finite probes for coarsening phase banks.

Run from the repository root:
  uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/coarsening_phase_banks/evidence/main.py

The checked clauses and finite input domains are listed in README.md. Inputs
are generated deterministically from the exact parameters retained in util/;
no prior JSON output is read. Arithmetic uses integers, Fraction, exact SymPy
polynomials and python-flint integer matrices. Surplus diagnostics use certified
rational logarithm enclosures; all rankings use exact quality fractions.

Default: the full check; no reduced mode. Expected runtime: under one minute.
Dependencies: the repository environment, SymPy and python-flint. Products are
written only to output/. Every failed obligation exits nonzero under python -O.
These are finite computations and controls. Infinite statements require the
separate mathematical proofs; no probe asserts a divergent ordinary supplier.
"""

from contextlib import redirect_stdout
import importlib
import json
from pathlib import Path
from time import perf_counter_ns
import traceback

from tools import Checker, evidence_parser
from util import common


LEGS = (
    'multijump_test',
    'multithreshold_test',
    'phase_lattice_test',
    'boundary_torsion_test',
    'moving_threshold_test',
    'source_guard_test',
    'proper_height_test',
    'phase_kernel_pressure',
    'chronological_boundary_pressure',
    'chronological_pulses',
)


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    started = perf_counter_ns()
    completed = []
    for name in LEGS:
        before = common.OBLIGATIONS
        leg_started = perf_counter_ns()
        print(f'Running {name}', flush=True)
        try:
            module = importlib.import_module(f'util.{name}')
            with (output / f'{name}.txt').open('w') as transcript:
                with redirect_stdout(transcript):
                    module.main()
        except Exception:
            checker.check(f'{name}: all exact finite obligations', False)
            traceback.print_exc()
            common.CHECKER.finish()
            return checker.finish()
        count = common.OBLIGATIONS-before
        checker.check(f'{name}: {count} exact obligations', count > 0)
        completed.append(dict(name=name, obligations=count,
                              elapsed_ms=(perf_counter_ns()-leg_started)//1_000_000))
    checker.check('all ten full finite domains replayed', len(completed) == len(LEGS))
    checker.check('all exact obligations passed', common.CHECKER.passed)
    summary = dict(legs=completed, total_obligations=common.OBLIGATIONS,
                   elapsed_ms=(perf_counter_ns()-started)//1_000_000,
                   scope='finite controls and exact witness checks; not a cofinal supplier')
    (output / 'summary.json').write_text(json.dumps(summary, indent=2)+'\n')
    print(json.dumps(summary, indent=2))
    common.CHECKER.finish()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
