"""Exact author evidence for L8250--L8254 and the prefix-graft research.

Run from the repository root:
uv run --no-sync python wiki/research/models_computation/relational_induction/prefix_grafts/evidence/main.py

Only exact standard-library arithmetic and the repository Checker are used.
The full 4,832,899-case two-block box is exhaustive within analytically proved
bounds; the 84,830-word small test only calibrates the general proof. Additional
checks reconstruct native source witnesses, original prices, the retained
3,189 ladder cylinders, the 5,000-count rational resonance window, one fixed
integer's complete pre-descent one-block test, and the disjoint-cycle controls.
Expected runtime: under a minute on one CPU; memory below 512 MiB.
--quick performs the same coverage. No generated output is an input.
This is author evidence, not independent review or a convergence proof.
"""

from tools import evidence_parser
from util import clauses, finite_bounds
from util.common import CHECK


def main():
    evidence_parser(__doc__).parse_args()
    clauses.graft()
    clauses.half_family()
    clauses.ladder()
    finite_bounds.calibration()
    finite_bounds.one_block()
    finite_bounds.two_blocks()
    finite_bounds.pruned_two_blocks()
    clauses.rational_anchor()
    clauses.deep_guard()
    clauses.actual_selector()
    clauses.controls()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
