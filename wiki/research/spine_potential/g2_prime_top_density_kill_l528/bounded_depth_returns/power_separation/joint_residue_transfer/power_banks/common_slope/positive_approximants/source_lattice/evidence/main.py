"""Exact tests of gain limits, guarded power cylinders and two-place lattices.

Run from the repository root with uv run --no-sync python at this path.
Full deterministic mode, normally under ten seconds; no quick subset.
Integer and rational obligations reproduce the finite examples of L4784,
L4785 and their research analysis. Floats only display gain diagnostics.
Inputs are existing corpus fixtures resolved relative to the scripts.
Finite tests do not prove uniform separation, an infinite-future theorem,
a boundary count, or unrestricted H2. The accompanying proofs state scope.
"""

import json
from pathlib import Path

from util import arithmetic, lattice

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    results = {}
    legs = (
        ("guarded_cylinders", arithmetic.guard_tests),
        ("switch_target_heights", arithmetic.height_tests),
        ("positive_gain_examples", arithmetic.gain_tests),
        ("source_cost_and_real_bands", arithmetic.auxiliary_and_real_tests),
        ("one_source_eight_cuts", arithmetic.mixed_lattice_tests),
        ("literal_source_lattices", lattice.original_source_tests),
        ("exact_positive_pairs", lattice.small_exact_lattice_tests),
        ("nonlinear_valuation_limits", lattice.norm_and_polynomial_tests),
        ("periodic_guards_and_controls", lattice.periodic_normalization_tests),
        ("boundary_incidence_limit", lattice.boundary_count_first_test),
    )
    for name, function in legs:
        try:
            results[name] = function()
            checker.check(name, True)
        except (Exception, SystemExit) as error:
            checker.check(name, False, f"{type(error).__name__}: {error}")
            return checker.finish()
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "results.json").write_text(
        json.dumps(results, indent=2, default=str) + "\n"
    )
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
