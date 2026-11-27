"""Exact finite evidence for even graphs and complete paired corrections.

From the repository root:
uv run --no-sync python -O wiki/theory/g1_tower/L3758_even_graph_projection/evidence/main.py

Default and --quick have the same coverage. Python integers, Fractions and
SymPy check four rank censuses, six complete reconstructions, nine periodic
controls and eleven coupled Gram trials. Runtime is normally under a minute.
No quadrature is consumed. Universal projection and rationality are proved in
the owning proof, not inferred from these finite tests. JSON is disposable.
"""

from fractions import Fraction as Q
from pathlib import Path

from tools import Checker, evidence_parser
from util import exit_tests, paired_exit


def main():
    evidence_parser(__doc__).parse_args()
    (Path(__file__).resolve().parent / "output").mkdir(exist_ok=True)
    check = Checker(quiet=True)
    exits = exit_tests.main()
    check.check(
        "exact distinct-prefix rank coverage",
        [tuple(r[k] for k in ("N", "even_rows", "absolute_rank", "timed_rank", "relative_timed_rank"))
         for r in exits["censuses"]]
        == [(71, 29, 18, 19, 19), (118, 56, 47, 48, 48),
            (288, 125, 108, 109, 109), (330, 134, 116, 117, 117)],
    )
    check.check("complete exit and periodic coverage", len(exits["completion"]) == 6 and len(exits["controls"]) == 9)
    source41 = next(r for r in exits["corrections"] if r["n"] == "41" and r["N"] == 10)
    check.check(
        "stripped correction is not a free lift",
        source41["stripped_optimal_ray_energy"] == "55/16"
        and source41["same_stripped_trial_full_energy"] == "2609/256",
    )
    paired = paired_exit.main()
    check.check("complete coupled trial coverage", len(paired) == 11)
    check.check("every paired trial pays both norms", all(Q(r["energy"]) == Q(r["multiplier_norm"]) + Q(r["product_norm"]) for r in paired))
    check.check("every trial improves its own seed", all(Q(r["energy"]) < Q(r["seed_energy"]) for r in paired))
    deep = next(r for r in paired if r["n"] == "41" and r["N"] == 8 and r["degree"] == 2)
    returned = next(r for r in paired if r["n"] == "41" and r["N"] == 10 and r["degree"] == 2)
    check.check("deep gain and complete following-return charge", Q(deep["energy"]) == Q(204, 35) and Q(returned["energy"]) > Q(deep["energy"]))
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
