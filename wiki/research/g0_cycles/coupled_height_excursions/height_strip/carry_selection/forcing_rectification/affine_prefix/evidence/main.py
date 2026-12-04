"""Check exact source modes, detached prefix repairs and unit bracketing.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/affine_prefix/evidence/main.py

Python integer and Fraction arithmetic; repository Checker and evidence_parser;
eleven source words retained in assets/sources.json. Full mode reconstructs all
source equations, mode denominators, primitive affine-root failures, complete
half-word tests for forcing 59/2741/2617, all declared prefix-tail domains and
their endpoint/carry/rank checks, signed controls, and the finite unit-cell
exclusion for the nontrivial adjacent bracketing family. Expected runtime is a
few seconds and memory below 1 GiB. There is no reduced quick domain. This
checks author evidence, not independent verification or unit-source existence.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import exact_modes, prefix_checks


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    results = {}
    for label, module in (
        ("source_modes", exact_modes),
        ("prefix_and_bracketing", prefix_checks),
    ):
        try:
            results[label] = module.run()
        except Exception as exc:
            checker.check(label, False, f"{type(exc).__name__}: {exc}")
        else:
            checker.check(label, True)
    if "source_modes" in results:
        rows = results["source_modes"]["sources"]
        by_d = {row["d"]: row for row in rows}
        checker.check(
            "all eleven retained source words reconstructed",
            len(rows) == 11 and len(by_d) == 11,
        )
        expected = {
            59: (1, 59), 2741: (1, 2741), 2617: (2617, 1),
            125: (125, 1), 251: (251, 1), 5063: (83, 61),
            4371895: (29, 150755), 83066005: (29, 150755),
        }
        checker.check(
            "complementary exact denominator witnesses",
            all((by_d[d]["denominator_S"], by_d[d]["denominator_U"]) == v
                for d, v in expected.items()),
        )
        checker.check(
            "complete declared native half-word counts",
            [by_d[d]["native_half_words"] for d in (59, 2741, 2617)] == [0, 0, 504]
            and all(by_d[d]["unit_half_words"] == 0 for d in (59, 2741, 2617)),
        )
    if "prefix_and_bracketing" in results:
        data = results["prefix_and_bracketing"]
        expected = {
            59: [(4, 0), (14, 0), (36, 0)],
            125: [(48, 0), (179, 0), (629, 0)],
            251: [(30, 0), (134, 0), (492, 0)],
            2617: [(12, 1), (43, 6), (133, 18)],
            2741: [(12, 0), (55, 0), (215, 0)],
            5063: [(10, 0), (34, 1), (105, 6)],
            4371895: [(16, 0), (50, 0), (189, 0), (658, 0), (2526, 0), (8431, 1)],
            83066005: [(16, 0), (50, 0), (189, 0), (658, 0), (2526, 0), (8431, 1)],
        }
        observed = {
            row["d"]: [(r["tail_tests"], r["accepted"]) for r in row["repairs"]]
            for row in data["prefix_repairs"]
        }
        checker.check("complete declared prefix domains and exact acceptance counts", observed == expected)
        checker.check(
            "native acceptance never substituted for full unit D",
            all(r["unit_accepted"] == 0 for row in data["prefix_repairs"] for r in row["repairs"]),
        )
        first = {
            row["d"]: next((r["closest"] for r in row["repairs"] if r["closest"]), None)
            for row in data["prefix_repairs"]
        }
        checker.check(
            "explicit detached witness translations and signed charges",
            all(first[d] is not None and
                (first[d]["shift"], first[d]["signed_charge"]) == values
                for d, values in {
                    2617: (-16384, -428769280),
                    5063: (512, 1954816),
                    4371895: (-5196672, 1889637860757),
                    83066005: (-98736768, 35903119354383),
                }.items()),
        )
        jump = data["adjacent_nontrivial_unit_jump"]
        checker.check(
            "nontrivial adjacent starts and unequal exchanged endpoints",
            jump["tests"][0]["starts"] == [1065151889408, 1065151889409]
            and jump["tests"][0]["ends"] == [1078036791296, 1024856333696],
        )
        checker.check(
            "exact minimum cutoff and all 99 ordinary descents",
            jump["minimum_odd_cutoff"] == 200
            and len(jump["minimum_exclusions"]) == 99
            and jump["maximum_descent_steps"] == 37,
        )
    output = Path(__file__).resolve().parent / "output"
    output.mkdir(exist_ok=True)
    (output / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
