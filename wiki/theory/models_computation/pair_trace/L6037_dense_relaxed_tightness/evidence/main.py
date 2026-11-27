"""Recompute the dense relaxed bound and directly screen finite full guards.

From the repository root: uv run --no-sync python -O <this path>.
Default and --quick both resolve every odd m<=10000 and enumerate all heads
of length <=16 at times <=12. Normally under one minute and below 1 GiB.
Requires Python and the repository tools package; no external or scratch data.
The analytic first-hit and tail proof extends the rational sum to all times
and heads. Direct finite unions are lower bounds, not that infinite proof.
No fixed-positive-integer or Collatz convergence conclusion is tested.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser
from util.boundary import run as boundary_bound
from util.direct_guards import run as direct_guards


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    result = boundary_bound()
    checker.check("all finite first-hit inputs resolved, with unique side indexing",
                  (result["cutoff"], result["first_hit_count"],
                   result["boundary_count"]) == (10000, 1621, 811))
    checker.check("exact finite side sums in the two residue classes",
                  [F(r["finite_side_bound"]) for r in result["bounds"]]
                  == [F(5494136277, 21474836480),
                      F(3667781943, 21474836480)])
    checker.check("initial heads plus analytic tail give the strict claimed bounds",
                  [F(r["total_bound"]) for r in result["bounds"]]
                  == [F(18741452940841, 71575629987840),
                      F(55599591938323, 71575629987840)]
                  and all(F(r["total_bound"]) < F(r["claimed_upper_bound"])
                          for r in result["bounds"]))
    finite = direct_guards()
    checker.check("separate direct full-guard union, length 16 and horizon 12",
                  (finite["max_length"], finite["horizon"]) == (16, 12)
                  and [F(r["finite_union_measure"]) for r in finite["rows"]]
                  == [F(523, 6561), F(2671, 6561)])
    checker.check("full finite guarded word and minimal-cylinder coverage",
                  [(r["guarded_gaining_words"], r["minimal_cylinders"])
                   for r in finite["rows"]] == [(570, 41), (11339, 61)])
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
