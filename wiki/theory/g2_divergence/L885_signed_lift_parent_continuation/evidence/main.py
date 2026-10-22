"""L885 actual positive parent-continuation and exit controls.

From the repository root: uv run --no-sync python <this path>.
Uses exact retained inputs and the in-tree source-window implementation.
Full mode tests 585 actual positive realizations on all unimodular pairs
with A_i<=8, r=1,2,3 and the stated valuation boundaries, and 210
actual preceding contexts; quick uses A_i<=5 and 84 contexts.
Both run the six retained long realizers and bounded recenter
controls. No files written, no divergent orbit or cofinality asserted.
"""

from __future__ import annotations

import json
from pathlib import Path
import runpy
import sys
from time import perf_counter

from tools import Checker, evidence_parser


def main() -> int:
    args = evidence_parser(__doc__).parse_args()
    checks, started = Checker(), perf_counter()
    directory = (
        Path(__file__).resolve().parents[4]
        / 'research/g2_divergence/coset_minimum_reduction_l568/leads'
        / 'number_wall_certificates/state_reopen/evidence/source_windows'
    )
    try:
        sys.path.insert(0, str(directory))
        code = runpy.run_path(str(directory / 'main.py'))
        data = json.loads((directory / 'assets/cases.json').read_text())
        code['retained_realizers'](data)
        checks.check('six actual positive long realizers at the exact boundaries', True)
        count = code['continuation_grid'](5 if args.quick else 8)
        checks.check('both conductor signs, both parents and exact exit depth', True)
        preceding = code['preceding_grid'](5 if args.quick else 8)
        checks.check('actual preceding contexts and three-adic lift criteria', True)
        local_count = code['local_recenter_controls'](data)
        checks.check('cropping and bounded local recentering controls', True)
        print(
            {
                'positive_realizations': count,
                'preceding_contexts': preceding,
                'local_recenter_samples': local_count,
            }
        )
    except (ArithmeticError, ValueError, KeyError, TypeError, OSError) as error:
        checks.check('L885 evidence complete', False, str(error))
    print(f'Elapsed seconds: {perf_counter() - started:.3f}')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
