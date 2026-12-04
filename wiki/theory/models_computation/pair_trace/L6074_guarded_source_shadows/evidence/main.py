"""Check guarded source reductions and their finite normalization limits.

From the repository root run:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6074_guarded_source_shadows/evidence/main.py
Full and quick modes coincide; expected under one minute and 1 GiB.
Uses exact integers and Fraction, the standard library and tools.Checker.
Checks all two- through nine-block GE words, three source lifts for each
normalized recipe, all two- through seven-block added-language words,
complete pre-contraction atlases below 25 and 82159, and both map controls.
These checks do not exclude any infinite positive block itinerary.
"""

import json
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
import affine_shadow as affine
import canonical_shadow as canonical
import additional_targets as targets
from support import checks


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    original = affine.checks()
    recipes = canonical.check_recipes()
    atlas = [canonical.full_atlas(x) for x in (25, 82159)]
    controls = canonical.control_tests()
    added = [targets.check_case(c) for c in targets.CASES]
    checker.check("GE integer copies with finite lookahead retained",
                  (original["finite_originals"], original["shadow_transitions"])
                  == (1020, 6152))
    checker.check("full unequal heads on every stated source lift",
                  recipes["tests"] == 3060
                  and [x["donor"] for x in recipes["samples"]]
                  == [623, 1383, 5047, 4123])
    checker.check("complete strict-head absence at both targets",
                  [(x["sources"], x["states"], x["max_first_contraction"],
                    x["max_height"], x["gaining_heads"]) for x in atlas]
                  == [(12, 44, 7, 80, []),
                      (41079, 244277, 135, 785412368, [])])
    checker.check("GE formula rejects both control maps",
                  [x["remainder_mod36"] for x in controls] == [26, 2])
    checker.check("added ceiling coordinates and actual eleven-step copy",
                  [(x["ceiling_transitions"], x["shadow_transitions"],
                    x["zero_one_residues"]) for x in added]
                  == [(1284, 0, [0, 7]), (1284, 1284, [0, 221])])
    checker.check("one-block affine screens have their declared scope",
                  [x["fixed_affine_map_count"] for x in added] == [3, 1710])
    checker.check("necessary join shift fails on every eleven-step edge",
                  len(added[1]["necessary_join_shift_mismatches"]) == 4)
    checker.check("all exact guards remain active under optimization", checks.passed)
    output = HERE / "output"
    output.mkdir(exist_ok=True)
    (output / "checks.json").write_text(json.dumps({
        "original": original, "recipes": recipes, "atlases": atlas,
        "controls": controls, "additional_languages": added,
    }, indent=2) + "\n")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
