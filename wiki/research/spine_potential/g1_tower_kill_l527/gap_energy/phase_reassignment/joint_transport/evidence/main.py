"""Exact finite evidence for L3835--L3841 and paid joint transport.

Regenerates the original integral fixtures, replays 78 retained signed lifts,
and checks residue, split, gluing and common-phase identities in both controls.
Integer and rational comparisons decide every claimed finite inequality.
Logs are presentation only. Expected runtime: under five minutes.
Default is the full check; no search log or cached success is an input.
The proof's fixed-dimensional arithmetic constants and asymptotic conclusions
are not tested by this finite program. See the adjacent evidence page.
"""

import contextlib
import json
from pathlib import Path
import sys
import traceback

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
import common_phase
import coupled
import replay
import residue_prices


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    steps = [
        ('forward residue size and repeated lucky phases', residue_prices.fr_checks),
        ('literal two-block counterexample', residue_prices.literal_checks),
        ('height-linear potential counterfamilies', residue_prices.potential_checks),
        (
            'bank elimination, original fixtures and affine controls',
            residue_prices.bank_free_checks,
        ),
        (
            'same-sign split identities and exact total bounds',
            residue_prices.splitting_checks,
        ),
        (
            'maximum-height counterfamily and shared repair',
            residue_prices.height_sharing_checks,
        ),
        ('signed terminal gluing identity and bound', coupled.gluing_checks),
        (
            'nearest-point reduction in a finite coefficient domain',
            lambda: coupled.coupled_checks('small'),
        ),
        (
            'optimized actual negative and multiplier-five controls',
            lambda: coupled.coupled_checks('controls'),
        ),
        ('general common-phase comparison and both regimes', common_phase.joint_audit),
        ('restricted signed-difference comparison', common_phase.audit),
        ('fixed-source high-height norm witnesses', common_phase.witnesses),
        ('exact intermediate outside coefficient price', common_phase.cascade_price),
        ('all retained original-row signed lifts', replay.witnesses),
        ('ordered growing-support calibration witnesses', replay.staircases),
        ('endpoint-phase and support-cost scope counters', replay.scope_counters),
    ]
    for index, (label, run) in enumerate(steps):
        try:
            with (output / f'check_{index:02d}.txt').open('w') as stream:
                with contextlib.redirect_stdout(stream):
                    result = run()
                    print(json.dumps(result, indent=2))
        except Exception:
            checker.check(label, False, traceback.format_exc())
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
