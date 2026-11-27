"""Check fixed-source renewals, exact witnesses and bounded first tests.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py

Exact clauses: finite quarter-radical renewal and outgoing boundary identities;
original-prefix prices; all predecessor guards; complete B12 multiplier
fraction enclosures; the B7 even-return counterexample; moving source families;
first-window image transfer; integer exponent certificates; and the retained
13,20,27,31,81809,63728127 and all-odd controls. Complete conditional-image
moments use rational arithmetic. Band sums for the joint likelihood and
even-return norms are floating diagnostics only. No finite test proves a
uniform power bound or L529. All helpers have explicit failures under -O.
Only the standard library and tools are required. Single threaded; normally
under a few minutes and 2 GiB. Disposable products go to ignored output/.
The default and --quick run the same declared domain.
"""

from fractions import Fraction as F
import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    checker = Checker()
    data = {}
    flags = ["-O"] if sys.flags.optimize else []
    domains = (("moment_checks", []), ("image_transfer", ["18"]),
               ("joint_likelihood", ["16"]), ("source_structure", []),
               ("quarter_renewal", []), ("even_returns", ["14"]),
               ("survival_languages", []))
    for name, args in domains:
        try:
            with (out / (name + ".log")).open("w") as log:
                subprocess.run([sys.executable, *flags, str(HERE / "util" / (name + ".py")),
                                str(out / (name + ".json")), *args],
                               stdout=log, stderr=subprocess.STDOUT, check=True)
            data[name] = json.loads((out / (name + ".json")).read_text())
            checker.check(name + " explicit mathematical obligations", True)
        except Exception as exc:
            checker.check(name + " complete replay", False, str(exc))
    if len(data) != len(domains):
        return checker.finish()
    try:
        m = data["moment_checks"]
        checker.check("complete B12 multiplier witnesses and periodic-word coverage",
            [r["p"] for r in m["flat"]] == [2, 4]
            and all(r["intervals"] == 6655 and F(r["lower"]) > F(r["threshold"])
                    for r in m["flat"])
            and m["periodic"]["checked"] == 360
            and m["periodic"]["largest_prefix_bits"] == 176)
        exact_fractions = {
            2: ("152921942342981575867/668559513435000812474",
                "152921942342984301280/668559513434972994569"),
            4: ("644634006954945610351423/2831780947445077337530166",
                "644634006954957014161060/2831780947444960928032301"),
        }
        checker.check("filed B12 rational enclosures match the recomputation",
            all((row["lower"], row["upper"]) == exact_fractions[row["p"]]
                for row in m["flat"]))
        t = data["image_transfer"]
        checker.check("complete first-word recurrence and conditional-moment domain",
            t["transfer"][-1] == dict(H=12, states=1535, sources=4096, largest_multiplicity=18)
            and [r["H"] for r in t["bands"]] == list(range(8, 19)))
        c = next(r for r in t["bands"] if r["H"] == 8)
        checker.check("conditional unit-constant counterexample",
            F(next(r["ratio15"] for r in c["conditional"] if r["o"] == 5))
            == F(3317184, 2734375) > 1)
        critical = [F(row["ratio15"]) for band in t["bands"]
                    for row in band["conditional"]
                    if 3**row["o"] > 2**(band["H"]-2)
                    and 3*row["o"] <= 2*band["H"]]
        checker.check("exact complete critical conditional-moment range",
            min(critical) == F(56341504, 68359375)
            and max(critical) == F(3317184, 2734375) < 2)
        j = data["joint_likelihood"]
        checker.check("all original 28-window futures retained",
            [r["H"] for r in j["bands"]] == list(range(8, 17))
            and all(len(r["trace"]) == 28 for r in j["panels"])
            and {13, 20, 27, 31, 81809, 63728127}.issubset({int(r["z"]) for r in j["panels"]}))
        s = data["source_structure"]
        checker.check("ordinary surviving-source multiplicities",
            s["collisions"]["survived"] == [546, 160, 64, 20]
            and s["collisions"]["groups"] == 790
            and s["collisions"]["max_multiplicity"] == 1)
        q = data["quarter_renewal"]
        checker.check("original-price and finite-boundary coverage",
            q["original_price_atoms"] == 4108
            and q["finite_renewal"]["sources"] == 2742
            and q["finite_renewal"]["one_step_checks"] == 10968
            and q["finite_renewal"]["even_phase_checks"] == 21936
            and q["predecessors"]["targets"] == 683)
        e = data["even_returns"]
        checker.check("actual even-return conjugation and inverse guards",
            e["exact"]["conjugations"] == 5461
            and e["exact"]["predecessor_targets"] == 1024
            and [r["H"] for r in e["exact"]["crt_counts"]] == [4, 8, 12])
        witness = e["unit_constant_counterexample"]
        checker.check("exact noncontraction witness at B7 and age 11",
            (witness["H"], witness["G"]) == (7, 11)
            and F(witness["scaled_lower"]) * F(31, 32)**11 > 1
            and F(witness["scaled_lower"]) > 2)
        checker.check("finite source-pairing coverage, without extrapolation",
            [r["H"] for r in e["bands"]] == list(range(1, 15))
            and all(r["G"] == 128 for r in e["bands"])
            and e["truncated_source_pairing"]["maximum_source"] == 32766
            and len(e["distinct_return_coercivity"]) == 14)
        checker.check("finite floating mass diagnostics, no infinite upper bound",
            max(row["max_scaled"] for row in e["bands"]) < 4
            and e["truncated_source_pairing"]["max_weighted"] <= 1
            and e["truncated_source_pairing"]["max_unweighted"] <= 1)
        r = F(49, 80)
        beta3 = (9*r*F(8, 5)**3 + F(1, 16) - 1 - 9*r)/9
        checker.check("fixed third-window price fits quartic allowance",
            3**5 < 2**8 and (1 + F(1, 3**8))**16 < 2
            and beta3 < F(9, 5) < F(17, 8)
            and F(4, 5)*F(66, 64)**4 < 1)
    except Exception as exc:
        checker.check("coverage and witness validation", False, f"{type(exc).__name__}: {exc}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
