"""Replay exact ternary certificates, late-source counts and full residuals.

Run: uv run --no-sync python
wiki/theory/g1_tower/L3727_ternary_graph_mass_cascade/evidence/main.py
Allow a few minutes and 4 GiB, one thread. Integer/Fraction arithmetic only;
the only dependencies are the standard library and repository tools package.
Default coverage includes every retained source cut, the 3782-state witness,
and all full residual products. --quick skips the large residual family and
the 1890/3782-state fourth-moment counts, and reports this reduced coverage.
No files are written. These finite tests do not prove an H1 upper estimate.
"""

import json
from fractions import Fraction
from pathlib import Path
import sys

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from graph import checker, fourth_moment, levels, orbit, pair_sum_fourth, require, staircase
from residual import energy, run


def main():
    args = evidence_parser(__doc__).parse_args()
    cases = json.loads((HERE / "assets/certificates.json").read_text())
    require([(r["n"], r["N"]) for r in cases] ==
            [("65535", 16), ("65535", 23), ("65535", 40),
             ("9", 11), ("9", 14), ("25", 4), ("57", 4)], "required cascade cuts")
    best = {}
    for row in cases:
        xs = orbit(int(row["n"]), count=row["N"])
        computed, _, total, _ = levels(xs)
        require(computed == row["levels"], "every signed rational cascade coefficient")
        require(str(total) == row["best_sum"], "complete certificate sum")
        best[int(row["n"]), row["N"]] = total
    require(best[9, 14] < best[9, 11], "exact failure of return monotonicity")
    require(best[65535, 40] - best[65535, 23] < Fraction(9, 1000), "small tested return payment")
    for key, lower, upper in (((65535, 23), 172, 174), ((65535, 40), 181, 182),
                               ((9, 11), 194, 196), ((9, 14), 189, 190)):
        require(Fraction(lower, 1000) < best[key] < Fraction(upper, 1000), "displayed exact certificate interval")
    require(best[65535, 40] > best[65535, 23], "positive but insufficient tested gain")
    for D in (4, 8, 16, 32, 64):
        xs = orbit((1 << D) - 1, count=D)
        base_sum = sum((Fraction(L - 1, (D + L - 1) ** 2) for L in range(2, D + 1)), Fraction(0))
        require(levels(xs, cubic=False)[1] == Fraction(8, 9) * base_sum, "homogeneous ternary formula")
        require(levels(xs, cubic=False, base=2)[1] == base_sum, "homogeneous binary comparison")

    rows = json.loads((HERE / "assets/additive.json").read_text())
    require([(r["a"], r["c"], r["N"]) for r in rows] ==
            [(3, 1, N) for N in (16, 23, 40, 11, 14, 90, 350, 1890)] +
            [(3, -1, 30), (5, 1, 70), (3, 1, 3782)], "required additive domain")
    stair = staircase(60)
    require(stair.bit_length() == 1890, "fixed staircase source size")
    for row in rows:
        n, N = int(row["n"]), row["N"]
        if N in (90, 350, 1890, 3782):
            require(n == stair, "one original integer at every staircase cut")
        if args.quick and N >= 1890:
            continue
        xs = orbit(n, row["a"], row["c"], count=N)
        moment, maximum = fourth_moment(xs)
        require(moment == int(row["S2"]) and maximum == row["maximum"], "exact timed additive multiplicities")
        if N <= 350:
            require(moment == pair_sum_fourth(xs), "independent pair-sum fourth moment")
        if N == 3782:
            require(len(set(xs)) == N and xs[-1].bit_length() == 2525, "distinct late same-source states")
            require(N > 2 * n.bit_length() and xs[-1] % 2 == 1 and xs[-2] % 2 == 0, "late complete return endpoint")

    expected = json.loads((HERE / "assets/residuals.json").read_text())
    for row in expected:
        if args.quick and row["n"] == 65535:
            continue
        actual = run(row["n"], row["cuts"], row["steps"])
        fields = row["records"][0].keys()
        require([{key: record[key] for key in fields} for record in actual] == row["records"],
                "all residual energies, normalized origin and full product endpoints")
        if len(actual) == 2:
            energies = [Fraction(int(r["exact_energy_numerator"]), int(r["exact_energy_denominator"])) for r in actual]
            require(energies[1] > energies[0], "full return cost exceeds tested residual saving")
    for n, a, c, p in ((5, 3, -1, 3), (13, 5, 1, 7)):
        xs = orbit(n, a, c, count=10 * p)
        F = {(t, x): 1 for t, x in enumerate(xs)}
        h = {(0, 0): 1, (p, 0): -1}
        require(energy(h, 1, F) == 2 + 2 * p, "signed and quinary full periodic multipliers")
        terminal = levels(xs, cubic=False)[3]
        require(all(x == 0 for _, x in terminal), "repeated-state terminal retains time rows")
        require(len(terminal) > 1, "cycle terminal is not replaced by N+1")
    print("Reduced coverage: large residuals and long additive counts skipped." if args.quick
          else "Full exact cascade, additive, residual and periodic coverage completed.")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
