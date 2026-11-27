"""Exact fixed-original carry, burst, center and finite-menu evidence.

The default run checks all retained witnesses in both original residues,
whole depth cutoffs, six symbolic preload classes, four variable-depth
family cases, the declared periodic-partner domains, 611 continuation
menu candidates, and signed/quinary native controls. Integer and Fraction
arithmetic decide every claimed inequality; logarithms only label output.
Expected runtime is a few minutes. No quick mode or Lean dependency.
Finite models do not supply one divergent original or an all-future floor.

From the repository root:
uv run --no-sync python -O wiki/theory/g2_divergence/L4678_fixed_formula_shadow_bursts/evidence/main.py
"""

from contextlib import redirect_stdout
from pathlib import Path
import runpy
import sys
import traceback

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
LEGS = ('finite_witnesses', 'preload', 'centers', 'defect_family', 'periodic_partners', 'finite_menu')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    sys.path.insert(0, str(HERE / 'util'))
    for name in LEGS:
        with (output / f'{name}.log').open('w') as log:
            try:
                with redirect_stdout(log):
                    runpy.run_path(str(HERE / 'util' / f'{name}.py'), run_name='__main__')
            except Exception as exc:
                traceback.print_exc(file=log)
                checker.check(name, False, str(exc))
            else:
                checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
