"""Replay exact selector algebra, rounding, phase refutations and controls.

Run from the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/evidence/main.py

Default full checks: L2302--L2306, complete common-phase pencils of C,
all three canonical phases of every triple of W2/W4/P, conditional rounding
on all qualifying primitive words of lengths 3..7 over {1,2,3,4}, four
literal integer controls, same-run identities, 492 retained comparison
inputs, and three complete fixed-support coefficient boxes through 128.
The comparisons are not a census or a premise about absent cycles. All
inputs resolve from repository files; no scratch or cached success is read.
All mathematical decisions use exact integer or rational arithmetic.
Standard library and tools.Checker; estimated runtime under five minutes,
memory under 256 MiB. No compiler or external theorem is invoked.
"""
import json

from tools import evidence_parser
from util import algebra, comparisons, phases, rounding
from util.exact import CHECKER


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    for name, fn in (('real_small', algebra.real_small),
                     ('zero_classes', algebra.zero_classes),
                     ('five_label_rounding', rounding.run),
                     ('phase_pencil_refutation', phases.pencil_refutation),
                     ('moving_annulus_refutation', phases.triangle_refutation),
                     ('identities_and_controls', phases.identities_and_controls),
                     ('comparisons', comparisons.run)):
        print(name, json.dumps(fn(), sort_keys=True), flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
