# evidence: full
"""Replay the finite domains for paid source-path and phase consumers.

From the repository root, run:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/evidence/main.py

The full deterministic suite uses the retained complete deep/CRT constructors,
actual finite positive and negative-toll orbits, multiplier-five controls,
and the explicit entropy and signed-circuit witnesses. The repository's pinned
Python environment, including python-flint for the lattice exploration, is
required. Integer/Fraction comparisons certify finite norm identities and the
declared exact bounded optima. Numerical tree selectors are exploratory only.
Logs are numerical displays, never enclosures. The suite takes several minutes;
it neither certifies the cofinal H1 estimate nor the held arithmetic premise.
All regenerated products are disposable and written under output/.
"""

import contextlib
import json
from pathlib import Path
import sys
import time
import traceback

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import subtotal_checks as s
import path_checks as p
import phase_checks as t
import refund_checks as r


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    steps = [
        ('subtotal_ledger', s.ledger_suite),
        ('refund_circuits', r.refund_suite),
        ('path_fixtures', p.fixtures),
        ('local_splits', p.local_search),
        ('path_census', p.census),
        ('entropy', p.entropy),
        ('entropy_rows', p.entropy_rows),
        ('entropy_matching', p.entropy_matching),
        ('circuit_identity', p.circuits),
        ('broader_multipliers', p.bypass),
        ('paid_crt', p.paidcrt),
        ('interval_audit', p.path_audit),
        ('subset_witness', p.subset_search),
        ('nonprefix_fixtures', p.nonprefix_fixtures),
        ('positive_fold', p.positive_fold),
        ('path_controls', p.controls),
        ('delayed', t.delayed_tests),
        ('delayed_refined', t.refined_tests),
        ('paired', t.paired_tests),
        ('exact_delayed', t.exact_delayed_audit),
        ('phase', t.phase_tests),
        ('phase_valuation', t.phase_valuation_tests),
        ('bulk', t.bulk_tests),
        ('terminal', t.terminal_tests),
        ('terminal_audit', t.terminal_audit),
        ('pivots', t.pivot_tests),
        ('pivot_audit', t.pivot_audit),
        ('packets', t.packet_tests),
        ('packet_audit', t.packet_audit),
        ('calibrations', t.calibration_tests),
        ('phase_controls', t.phase_controls),
        ('signed_controls', t.control_tests),
        ('five_controls', t.added_five_controls),
    ]
    for label, run in steps:
        print(f'Checking {label}', flush=True)
        started = time.monotonic()
        try:
            with (output / f'{label}.json').open('w') as stream:
                with contextlib.redirect_stdout(stream):
                    result = run()
                    print(json.dumps(result, indent=2, default=str))
        except Exception:
            checker.check(label, False, traceback.format_exc())
        else:
            checker.check(label, True)
        print(f'Finished {label} in {time.monotonic() - started:.1f}s', flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
