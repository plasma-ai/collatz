"""Exact finite affine-floor, height and carry calibrations.

From the repository root:
    uv run --no-sync python -O \
      wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/affine_floor_probe/evidence/main.py

Checks the complete retained K29 height-two layered family, five native
cycles at declared height bounds, exact dyadic cells and two-ended windows,
16 abstract exit-class words, 2090 declared Mersenne prefix cases, and the
finite narrow-table and incoming-carry domains stated by the owner.
The arithmetic is exact Python integers and fractions. Dependencies are the
standard library, tools.Checker, and the in-tree L2466 layered solver.
Required witness records live in assets/witnesses.json; no cached output is
read. Products go to ignored output/. The default runs the full declared
finite domain, with no reduced quick mode. Expected runtime is about five seconds
on one processor, within 2 GiB. These are author checks, not an all-source
existence proof, a verification of an infinite reduction, or independent review.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from time import perf_counter

sys.dont_write_bytecode = True

from util import class_carry, height_two_carry, radial_carry

from tools import Checker, evidence_parser


def canonical(value):
    return json.loads(json.dumps(value, default=radial_carry.encode))


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()
    checker = Checker(quiet=args.quiet)
    base = Path(__file__).resolve().parent
    output = base / "output"
    output.mkdir(exist_ok=True)
    started = perf_counter()
    try:
        witnesses = json.loads((base / "assets" / "witnesses.json").read_text())
        radial_carry.require(
            set(witnesses) == {
                "best_common_offset", "dyadic_cells", "rational_window_guard",
                "wide_mersenne_prefix",
            },
            "complete witness domains",
        )
        radial = canonical(radial_carry.run())
        radial_carry.require(
            [radial[key] for key in (
                "admitted", "covered", "unit_floor", "forcing_floor",
                "unit_centered", "forcing_centered",
            )] == [293, 12489900, 0, 0, 0, 1],
            "complete layered-family strip counts",
        )
        radial_carry.require(
            radial["best_centered"] == witnesses["best_common_offset"],
            "retained whole-word common-offset witness",
        )
        checker.check("complete K29 layered-family and strip calibration", True)

        # Pass newly reconstructed data directly, never a saved success file.
        height = canonical(height_two_carry.run(radial))
        radial_carry.require(
            height["monotonicity_checks"] == 8190
            and height["exact_integral_windows"] == 123
            and len(height["false_normalized_minimum_filters"]) == 73,
            "complete declared order and arithmetic-window domains",
        )
        radial_carry.require(
            [len(case["lifts"]) for case in height["controls"]] == [1, 1, 1, 3, 1],
            "height-two native counts",
        )
        radial_carry.require(
            height["height_three_control"]["centered_scaled_width"] == "79/34",
            "height-three strip obstruction",
        )
        radial_carry.require(
            height["dyadic_cells"] == witnesses["dyadic_cells"],
            "two exact dyadic-cell witnesses",
        )
        radial_carry.require(
            witnesses["rational_window_guard"]
            in height["false_normalized_minimum_filters"],
            "retained rational-denominator guard",
        )
        checker.check("native returns, dyadic certificates and two-ended windows", True)

        carry, summary = class_carry.run()
        carry, summary = canonical(carry), canonical(summary)
        radial_carry.require(
            summary["abstract_tests"] == 16
            and summary["native_counts"] == [1, 1, 1, 3, 1]
            and summary["native_bounds"] == [2, 2, 5, 3, 5]
            and summary["prefix_tests"] == 2090
            and summary["narrow_table_checks"] == 16384
            and summary["incoming_carry_checks"] == 3584
            and len(summary["surviving_prefixes"]) == 45,
            "complete declared class and carry domains",
        )
        radial_carry.require(
            witnesses["wide_mersenne_prefix"] in carry["mersenne"],
            "retained width-five open prefix, ending at a source exponent seven",
        )
        checker.check("exit-class words and complete bounded native returns", True)
        checker.check("declared Mersenne-prefix, narrow-table and carry tests", True)
        for name, data in (("radial", radial), ("height", height), ("carry", carry)):
            (output / f"{name}.json").write_text(json.dumps(data, indent=2) + "\n")
        summary["scope"] = "Declared finite domains only; ordinary cyclic selection remains open."
        summary["python_optimized"] = not __debug__
        summary["seconds"] = round(perf_counter() - started, 3)
        (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    except Exception as error:
        checker.check("exact finite evidence", False, f"{type(error).__name__}: {error}")
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
