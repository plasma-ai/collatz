"""Replay paid closed-source images, block covers and exact counterexamples.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick both check the full declared finite domain. The program
uses Python integers, Fraction and SymPy from the repository environment.
Expected runtime is several minutes with less than four GiB memory. Required
positive witnesses are retained in assets; their replay does not run discovery.
Other probes recompute all their data into ignored output. No output is a
premise, no floating display is an inequality, and no finite check proves
uniform source selection or either external premise of the core exclusions.
"""

import json
from pathlib import Path
import subprocess
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
UTIL = HERE / "util"
OUTPUT = HERE / "output"


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    OUTPUT.mkdir(exist_ok=True)
    # Every leg is a fresh interpreter: monkey-patched discovery helpers cannot
    # leak between the exact decision, retained-witness replay and controls.
    legs = [
        ("retained_flow_and_core_witnesses", [str(UTIL / "replay_witnesses.py")]),
        ("complete_rank_one_and_local_zero_scopes", ["-c", "import sys; sys.path.insert(0, sys.argv[1]); import exact_flow; exact_flow.cr_checks(); exact_flow.rank_one()", str(UTIL)]),
        ("broader_forms_and_native_controls", [str(UTIL / "broader_and_controls.py")]),
        ("prime_signed_sum_and_height_bounds", [str(UTIL / "first_tests.py")]),
        ("prefix_order_and_four_height_classes", [str(UTIL / "ordered_core_cover.py")]),
        ("minimum_rooted_long_covers", [str(UTIL / "ordered_core_cover.py"), "--rooted"]),
        ("minimum_rooted_short_covers", [str(UTIL / "ordered_core_cover.py"), "--short"]),
        ("ordinary_blind_cover_counterfamily", [str(UTIL / "shadow_cover_barrier.py")]),
        ("closing_splice", [str(UTIL / "splice_repair.py")]),
        ("block_palettes_and_mixed_counterfamily", [str(UTIL / "palette.py")]),
        ("boundary_contexts_and_gap_free_obstruction", [str(UTIL / "boundary_contexts.py")]),
        ("divisor_bounds_and_complete_box_solver", [str(UTIL / "divisor_geometry.py")]),
        ("all_prescribed_parallel_quotients", [str(UTIL / "odd_quotients.py")]),
        ("declared_200_pair_recheck", [str(UTIL / "complete_long_pair.py")]),
        ("cyclic_filters_and_nine_actual_shifts", [str(UTIL / "shift_repair.py")]),
        ("complete_one_parameter_repair", [str(UTIL / "shift_basis.py")]),
        ("complete_homogeneous_image_decisions", [str(UTIL / "shift_saturation.py")]),
        ("all_155_native_saturation_controls", [str(UTIL / "saturation_controls.py")]),
        ("coefficient_dependent_index_guard", [str(UTIL / "index_guard.py")]),
        ("retained_homogeneous_witnesses", [str(UTIL / "replay_saturation.py")]),
    ]
    for name, args in legs:
        started = time.monotonic()
        command = [sys.executable, *(["-O"] if sys.flags.optimize else []), *args]
        log = OUTPUT / (name + ".txt")
        with log.open("w") as stream:
            result = subprocess.run(command, stdout=stream, stderr=subprocess.STDOUT, check=False)
        checker.check(name, result.returncode == 0, f"{time.monotonic() - started:.1f}s; diagnostic {log.name}")
        if result.returncode:
            print(log.read_text()[-5000:])
            return checker.finish()

    def read(name):
        return json.loads((OUTPUT / (name + ".json")).read_text())

    saturation = read("shift_saturation")
    checker.check("five distinct homogeneous source domains", [r["name"] for r in saturation["sources"]] == ["original 306", "modified 306", "third 306", "long trial 1", "long trial 3"])
    checker.check("all nonnative indices retained", [int(r["nonnative_index"]) for r in saturation["sources"]] == [19, 1, 1, 1, 1])
    checker.check("all 155 native control domains", len(read("saturation_controls")) == 155)
    checker.check("all eight complete rank-one decisions", [r["candidate_count"] for r in read("rank_one")["pairs"]] == [0, 1, 1, 2, 0, 0, 0, 0])
    checker.check("prefix algorithm independent small domains", read("ordered_core_cover")["small_fixed_cut_crosschecks"] == 726)
    checker.check("homogeneous selector independent small domains", saturation["small_crosschecks"] == 1000)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
