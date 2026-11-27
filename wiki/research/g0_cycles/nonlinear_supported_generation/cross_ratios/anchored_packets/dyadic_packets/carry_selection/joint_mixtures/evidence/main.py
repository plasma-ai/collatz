"""Exact author checks for joint carry and positive phase constructions.

Run with uv run --no-sync python -O followed by this repository-relative path.
All inputs are embedded. Default and --quick have identical coverage; outputs
are disposable. The written arguments, not finite samples, supply the general
transposition and phase-mixture theorems. No ordinary cyclic supplier is proved.
"""
import contextlib
import json
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__).parse_args()
    root = Path(__file__).resolve().parent
    output = root / "output"
    output.mkdir(exist_ok=True)
    sys.path.insert(0, str(root / "util"))
    check = Checker(quiet=True)
    data = {}
    names = ("transports", "joint_swaps", "joint_witness", "dyadic_packet",
             "mixtures", "moment_words", "coarse_assembly", "phase_packet")
    for name in names:
        with (output / (name + ".log")).open("w") as log:
            with contextlib.redirect_stdout(log):
                runpy.run_path(str(root / "util" / (name + ".py")), run_name="__main__")
        data[name] = json.loads((output / (name + ".json")).read_text())
        check.check(name + " reconstructed with explicit internal checks", True)
    check.check("clock grid coverage", data["transports"]["clock_checks"] == 13456)
    check.check("transposition grid coverage", data["joint_swaps"]["equal_clock_checks"] == 4046)
    witness = data["joint_witness"]
    check.check("native joint witness and single-swap exclusion",
                witness["k"] == 499 and witness["D"] == 6487
                and witness["deltas"] == [29160, 35840]
                and witness["source_max"] == "37895"
                and witness["target_max"] == "36599"
                and not witness["also_single_swap"])
    check.check("bounded witness search coverage", witness["checks"] == 1365)
    check.check("binary two-phase coverage", data["mixtures"]["binary_checks"] == 1740)
    check.check("complete moment domains",
                [(x["word_count"], x["convex"]) for x in data["moment_words"]["panels"]]
                == [(30, 0), (4995, 0), (784, 0)])
    check.check("complete specified coarse packet graphs",
                [(x["clock_returns"], x["literal_edges"], x["peak_edges"], x["successful_shifts"])
                 for x in data["coarse_assembly"]]
                == [(60, 21, 14, 0), (676, 164, 160, 0), (1052, 274, 186, 0), (306, 46, 46, 0)])
    check.check("ordinary coarse peak failure",
                data["mixtures"]["coarse_failure"]["target_max"] == 4445
                and data["mixtures"]["coarse_failure"]["source_max"] == 3233)
    check.check("guarded literal peak repair",
                data["moment_words"]["buffered"]["source_max"] == 1550209
                and data["moment_words"]["buffered"]["target_max"] == 1136189)
    check.check("dyadic ordinary witness",
                data["dyadic_packet"]["threshold"] == "24833/1823"
                and data["dyadic_packet"]["source"][0] == 12137439
                and data["dyadic_packet"]["target"][0] == 2370615)
    check.check("positive phase ordinary witness",
                data["phase_packet"]["threshold"] == "11307991/1402633"
                and data["phase_packet"]["source"][0] == 93645779935
                and data["phase_packet"]["target"][0] == 152562969655)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
