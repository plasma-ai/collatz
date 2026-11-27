"""Replay the declared dual, profile, prefix and paired-language domains.

Run with uv run --no-sync python -O <this file>. Only the Python standard
library and repository tools are required. Paths are file-relative. All
decisions use integers or Fractions. Every generated input is recomputed
before its consumer; output/ is disposable and never warrants a conclusion.
The quick flag runs the same complete domain. This does not prove the open
ordinary selector or the unbounded fragment-order conjecture, and does not
reverify L328 or the separate finite-period premise L12550.
"""

import contextlib
import json
import runpy
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from profile_locations import OUTPUT


def read(name):
    return json.loads((OUTPUT / (name + ".json")).read_text())


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    stages = [
        "dual_profile_probe", "dual_class_probe", "profile_residue_solver",
        "joint_dual_profile_probe", "dual_profile_extra_tests", "dual_profile_verify",
        "nonidentical_tail_first_test", "three_run_residual_first_test",
        "split_return_graphs", "paired_excursions", "prefix_lattice",
        "paired_order", "fragment_order", "control_replay",
    ]
    for stage in stages:
        print("Running " + stage, flush=True)
        with (OUTPUT / (stage + ".log")).open("w") as log:
            with contextlib.redirect_stdout(log):
                runpy.run_path(str(HERE / "util" / (stage + ".py")), run_name="__main__")
        checker.check("exact replay: " + stage, True)
    r = read("dual_class_results")
    checker.check("complete canonical quotient-class masks only",
                  [(x["complete_classes"], x["profiles"], x["admitted"]) for x in r]
                  == [(124584, 58997, 0), (124584, 1792, 0), (138, 14, 0)])
    r = read("nonidentical_tail_first_test")
    checker.check("134 actual unequal-tail sources and eight controls",
                  (r["tested"], r["controls"], r["actual_reversing_seeded"],
                   r["seeded_residue_failures"], r["unrestricted_paid_failures"])
                  == (134, 8, 10, 0, 57) and r["all_seeded_paid_lt_five"])
    r = read("three_run_residual_first_test")
    checker.check("complete stated three-run residual box",
                  (r["positive_words"], r["direct_physical_checks"],
                   r["half_residual_hits"], r["nonunit85_cases"])
                  == (27681, 471, 0, 8184))
    r = read("paired_excursions")
    checker.check("declared native catalog and all its qualifying cuts",
                  (r["catalog"], r["primitive_positive_min33"],
                   r["sources_with_seeded_excursions"], r["all_cut_failures"],
                   r["final_M_ge_five"]) == (940, 934, 5, 0, 5))
    r = read("prefix_lattice")
    checker.check("five exact prefix certificates, uniform in completing tails",
                  len(r) == 5 and sorted(x["length"] for x in r) == [31, 39, 46, 60, 463]
                  and all(not i["feasible"] for x in r for i in x["intervals"]))
    r = read("paired_order")
    checker.check("all complete block words through twelve blocks",
                  len(r["stats"]) == 12
                  and sum(x["adjacent_checks"] for x in r["stats"]) == 797160
                  and all(x["inversions"] == x["equalities"] == 0 for x in r["stats"]))
    r = read("fragment_order")
    checker.check("all contracting paired fragments through length thirty-six",
                  len(r["stats"]) == 36
                  and sum(x["contracting"] for x in r["stats"]) == 6517219
                  and r["stats"][-1]["all_fragments"] == 2092014
                  and all(x["inversions"] == x["equalities"] == 0 for x in r["stats"]))
    r = read("control_replay")
    checker.check("separate language predicate and excluded binary reversal",
                  r["language_exhaustive_checks"] == 131070
                  and r["paired_membership"] == [False, False])
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
