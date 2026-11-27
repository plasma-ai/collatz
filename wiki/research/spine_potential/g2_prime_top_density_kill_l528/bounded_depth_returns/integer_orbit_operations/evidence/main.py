"""Exact evidence for integer orbit operations and their stated finite limits.

From the repository root, run this path with uv run --no-sync python.
The full deterministic check uses Python integers, fractions and the locked
python-flint package. It reconstructs the labelled graph, the all-degree
automaton reduction, exact real-coefficient eliminations, affine state
systems, literal finite positive histories and all 48 rational controls.
It also checks the selected-height calibration. Expected runtime: under
two minutes, memory below 2 GiB. No solver verdict is a premise. Infinite
conclusions require the written reductions; finite lifts have varying seeds.
Generated output is ignored and never used as a cached success warrant.
"""

import contextlib
import io
import json
import runpy
import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parent
UTIL = BASE / "util"
OUT = BASE / "output"
VERTICES = {42, 74, 82, 84, 85, 86, 90, 106, 149, 165, 169, 170, 171, 173, 181, 213}
F = [-1, 0, -1, 0, 1, 1, 1, 1, -1]


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def run_module(name, mode=None):
    old_argv = sys.argv
    sys.argv = [str(UTIL / (name + ".py"))] + ([mode] if mode else [])
    captured = io.StringIO()
    try:
        with contextlib.redirect_stdout(captured):
            runpy.run_path(str(UTIL / (name + ".py")), run_name="__main__")
    finally:
        sys.argv = old_argv
        (OUT / (name + ("_" + mode if mode else "") + ".txt")).write_text(captured.getvalue())


def result(name):
    return json.loads((OUT / (name + ".json")).read_text())


def metadata_checks():
    d = result("profile_descent")
    need(d["finite_histories_checked"] == 260, "all stated positive P5 tests")
    need(len(d["optimality"]["all3_candidates"]) == 48, "complete rational candidate bank")
    states = result("profile_state_search")
    need([s["admitted"] for s in states] == [12, 18, 20, 20], "exact future-state classifications")
    need(all(s["least_positive_dyadic"] == "17" and not s["improvements"] for s in states),
         "no smaller slope in any tested future-state class")
    previous = result("previous_depth_profile")
    need(previous["tested"] == 180 and len(previous["solutions"]) == 7 and
         previous["positive_literal_histories"] == 243, "complete previous-depth classification")
    bispecial = result("filter_bispecial")
    exceptional = [4, 5, 7, 8, 9, 10, 11, 12, 15, 16, 17, 18, 19,
                   23, 24, 25, 26, 31, 32, 33, 39, 40, 47]
    need(bispecial["rejected_lengths"] == exceptional, "exact all-degree exceptional span list")
    elimination = result("filter_endpoint_elimination")
    need([r["degree"] for r in elimination] == [n + 1 for n in exceptional],
         "every exceptional span eliminated")
    need(all(not c.get("admissible_filters", []) for r in elimination for c in r["cases"]),
         "all real coefficient sign cases excluded")
    rho = sum(Fraction(c) * Fraction(243, 128)**i for i, c in enumerate(F))
    for mode, filename, count, minimum in (
        ("output", "graph_affine_completion", 1, Fraction(1)),
        ("leading", "graph_affine_leading", 140, rho),
    ):
        cocycles = result(filename)["solutions"]
        positive = sorted(Fraction(s["rho"]) for s in cocycles if Fraction(s["rho"]) > 0)
        contractions = [s for s in cocycles if 0 < Fraction(s["rho"]) < 1]
        need(len(cocycles) == 514 and sum(s["dyadic"] for s in cocycles) == count,
             "complete " + mode + " cocycle counts")
        need(positive[0] == minimum and len(contractions) == (mode == "leading"),
             "exact positive contraction scope for " + mode)
    dyadic = result("dyadic_filter_test")
    need([r["recurrent_sizes"] for r in dyadic["dyadic"]] == [[1, 1, 2], [1, 1], [1, 1], [1, 1]],
         "tested dyadic interpolation has only periodic components")
    need(all(not r["branching_components"] for r in dyadic["dyadic"]), "no hidden branching in that finite family")
    modular = result("modular_height_attack")
    need(modular["certificate_checks"] == 1804, "complete deterministic modular calibration")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    OUT.mkdir(exist_ok=True)
    sys.path.insert(0, str(UTIL))
    graph = json.loads((BASE / "assets/filter_graph.json").read_text())
    checker.check("graph input fidelity", graph["coeffs"] == F and
                  set(map(int, graph["core_edges"])) == VERTICES)
    modules = ["filter_bispecial", "filter_endpoint_elimination", "filter_seed_checks",
               "profile_descent", "profile_transfer_controls", "previous_depth_profile",
               "profile_state_search", "dyadic_filter_test", "modular_height_attack"]
    for name, mode in [(name, None) for name in modules] + [
        ("graph_affine_completion", "output"), ("graph_affine_completion", "leading")
    ]:
        label = name + (" " + mode if mode else "")
        try:
            run_module(name, mode)
            checker.check(label, True)
        except Exception as error:
            checker.check(label, False, f"{type(error).__name__}: {error}")
            return checker.finish()
    try:
        metadata_checks()
        checker.check("complete mathematical coverage and stated finite counts", True)
    except Exception as error:
        checker.check("complete mathematical coverage and stated finite counts", False,
                      f"{type(error).__name__}: {error}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
