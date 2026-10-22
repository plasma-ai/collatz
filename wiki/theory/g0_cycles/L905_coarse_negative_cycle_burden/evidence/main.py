"""Exact author evidence for L905's conditional negative-cycle burden.

Run from the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L905_coarse_negative_cycle_burden/evidence/main.py

Default and --quick agree. Recompute all negative starts of absolute
value 1..267, exact cycle/shadow and kernel-zero controls, and rational
logarithm margins. Dependency: the declared research helper below and
tools.Checker. Integer/Fraction arithmetic, seconds, no output files.
The infinite implication has a prose proof; BULK remains a hypothesis.
"""

from __future__ import annotations

from pathlib import Path
from runpy import run_path

from tools import Checker, evidence_parser


def main() -> int:
    """Recompute the finite clauses and fail on any unsuccessful control."""
    evidence_parser(__doc__).parse_args()
    wiki = Path(__file__).resolve().parents[4]
    helper = (wiki / 'research/spine_potential/no_nontrivial_t_cycles_l526'
              / 'routes/balanced_phase_exclusion/evidence/util/coarse_shadow_checks.py')
    functions = run_path(str(helper))
    checks = Checker()
    for function in ('constant_checks', 'shadow_controls', 'negative_kernel_controls'):
        for label, passed in functions[function]().items():
            checks.check(label, passed)
    passed, details = functions['negative_minimum_check'](267)
    checks.check('all 267 negative starting values enter a separately checked cycle',
                 passed and details.get('checked') == 267)
    mutated, details = functions['negative_minimum_check'](5, (1,))
    checks.check('deleting the five-cycle makes the finite check fail',
                 not mutated and details.get('failed_start') == 5)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
