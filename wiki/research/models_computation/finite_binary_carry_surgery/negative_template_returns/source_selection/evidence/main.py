"""Exact source-selection, cyclic-averaging, and paired-word controls.

Integers/Fraction only. The evidence index gives all finite domains; the
unbounded propositions use their written proofs. The sole input asset lists
45 offset/minimum witnesses, all reconstructed from native dynamics. No
discovery-search completeness is asserted. Expected runtime about one minute.
Default and --quick have the same domain. No Lean or external service.
"""

import json
from importlib import import_module
from pathlib import Path

from util.checks import checker, require
from util.overlap import check_overlap

from tools import evidence_parser


def run(names):
    for name in names:
        import_module("util." + name).main()
        print("Checked", name)
    check_overlap()
    output = Path(__file__).resolve().parent / "output"
    if "paired_word_test" in names:
        data = json.loads((output / "paired_word_test.json").read_text())
        require(
            data["complete_and_stated_counts"] == {"1": 1732, "3": 194},
            "complete paired-word test domains",
        )
        require(data["covered_control_cycles"] == 0, "bounded control coverage")
    if "carry_average_test" in names:
        data = json.loads((output / "carry_average_test.json").read_text())
        require(data["tested_triples"] == 9585, "complete representable-carry domain")
        require(
            data["height_failures"][0]["target_max"] == 15244088,
            "named native integral height failure",
        )
    if "scope_tests" in names:
        data = json.loads((output / "scope_tests.json").read_text())
        require(
            data["even_winding_binary_checks"] == 8184,
            "complete binary even-winding test domain",
        )
    if "first_tests" in names:
        data = json.loads((output / "first_tests.json").read_text())
        require(len(data["controls"]) == 45, "all retained cycle witnesses")
    return checker.finish()


def main():
    evidence_parser(__doc__).parse_args()
    return run(
        (
            "first_tests",
            "carry_repair_test",
            "closed_core_test",
            "mixed_core_test",
            "commuting_odd_test",
            "carry_average_test",
            "paired_word_test",
            "scope_tests",
        )
    )


if __name__ == "__main__":
    raise SystemExit(main())
