"""Exact quadratic circuit, complete signed-price and longer-head evidence.

From the repository root:
uv run --no-sync python -O wiki/theory/g1_tower/L3759_quadratic_pd_circuits/evidence/main.py

Default and --quick have the same coverage. Python integer/Fraction arithmetic
and SymPy recompute the classification's finite table, globally pd witnesses,
minimal fibre orders and marked moments. Normally takes several seconds.
The infinite exclusion of other pattern lengths is the written proof.
No sampled Haar price or cached output is an input. JSON is disposable.
"""

from fractions import Fraction as Q
import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import quadratic_circuits
from util.algebra import check_identity
from util.lattice import order_at
from util.moments import power_defect
from util.pd_dependency_search import orbit, v2


def main():
    evidence_parser(__doc__).parse_args()
    out = Path(__file__).resolve().parent / "output"
    out.mkdir(exist_ok=True)
    check = Checker(quiet=True)
    classified = quadratic_circuits.main()
    check.check("complete positive residual cases", {r["n"] for r in classified["actual_integer_cases"]} == {97, 146})
    check.check("all positive-denominator residual pairs", len(classified["complete_q1_table"]) == 16)
    xs, cycle = orbit(97)
    check.check("source 97 finite orbit and cycle", cycle == 74 and xs[74:] == [2, 1])
    check.check("global pd head before the first cycle", 9 < cycle and v2(xs[9] + 1) == 4 and max(3 * v2(x + 1) - 2 * t for t, x in enumerate(xs) if t >= 9) == -6)
    check.check("quadratic character and time relation", 2 * (xs[9] + 1) * 98 == 3 * (xs[4] + 1)**2 and 9 == 1 + 2 * 4)
    terms = [(i, x + 1) for i, x in enumerate(xs[:14])]
    moments = [power_defect(terms, 9, k) for k in (1, 2, 3, 4)]
    check.check("actual and freely marked complete moments", [(r["actual_moment"], r["free_moment"]) for r in moments] == [(14, 14), (822, 714), (79334, 59144), (9216382, 6056794)])
    lam = Q(1, 1000)
    lower = -54 * lam**2 - Q(59144, 3) * lam**3
    upper = -54 * lam**2 + Q(79334, 3) * lam**3
    increment = 5 * lam - 411 * lam**2
    check.check("exact negative signed credit and positive complete increment", lower == Q(-27643, 375000000) and upper == Q(-41333, 1500000000) and upper < 0 and increment == Q(4589, 1000000) > 0)
    lattice = [order_at(n, t) for n, t in ((97, 9), (871, 76), (871, 84))]
    check.check("true integer fibre orders", [r["order"] for r in lattice] == [1, 1, 1])
    longer = []
    ys, cyc = orbit(871)
    for t, d in ((76, 6), (84, 4)):
        score = 3 * d - 2 * t
        check.check(f"source 871 global pd at {t}", t < cyc and v2(ys[t] + 1) == d and max(3 * v2(y + 1) - 2 * i for i, y in enumerate(ys) if i >= t) == score)
        mm = [power_defect([(i, ys[i] + 1) for i in range(t + d + 1)], t, k) for k in (2, 3)]
        check.check(f"low-degree mixed defects at {t}", [r["defect"] for r in mm] == [0, 0])
        longer.append(dict(time=t, moments=mm))
    controls = [check_identity(*args) for args in ((97, 3, 1, 1), (146, 3, 1, 1), (5, 3, -1, 0), (13, 5, 1, 1))]
    check.check("signed and quinary identity controls", [r["residual"] for r in controls] == ["0", "0", "57/4", "351/4"])
    (out / "exact.json").write_text(json.dumps(dict(moments=moments, lattice=lattice, longer=longer, controls=controls), indent=2) + "\n")
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
