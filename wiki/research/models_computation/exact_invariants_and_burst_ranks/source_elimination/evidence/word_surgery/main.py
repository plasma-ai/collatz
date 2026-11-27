"""Recompute native word-surgery, quarter absorption and bounded failures.

Exact integer/rational arithmetic; full documented ranges are always run.
Each component is executed afresh, and no saved success is a premise.
Disposable JSON and component logs are written only under output/.
"""

import json
from pathlib import Path
import subprocess
import sys

from tools import Checker, evidence_parser

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
CASES = [
    ("three_runs", "complete rank-derived three-even-run exclusion"),
    ("prefix_edits", "bounded local multi-edit and clock-edit window"),
    ("negative_one_templates", "negative integer anchors and elementary payments"),
    ("negative_five_templates", "adjacent-edit template progressions and uniform certificates"),
    ("auxiliary", "directed source graft, selected reserve14 clocks and control cycles"),
    ("two_substitutions", "two substitutions before elementary payment"),
    ("cycle_deletion", "whole negative-cycle deletion and uniform forward certificates"),
    ("rational_cycles", "three rational centers and complete template progressions"),
    ("block_deletion", "actual-original block deletions and fixed original windows"),
    ("word_decoder", "carry supports, complete even-tail decoder and explicit witnesses"),
    ("adjacent_probe", "adjacent EE/OO original-rank cases"),
    ("adjacent_height", "adjacent surgery on the full specified height/unit panel"),
    ("adjacent_algebra", "all prefix normal forms and valuation regimes in the finite panel"),
    ("quarter", "literal quarter merger, exact guards and full rational price table"),
    ("absorbing_returns", "finite-code composition, per-code thresholds and absorption partition"),
    ("first_return", "first-return partition and expanding first-return counterexamples"),
    ("quarter_crosscheck", "second implementation of quarter prices, phase and controls"),
    ("return_crosscheck", "second implementation of seed/return/exit and natural minus mirror"),
]


def execute(stem, arguments=(), label=None):
    log = OUT / ((label or stem) + ".log")
    flags = ["-O"] if sys.flags.optimize else []
    with log.open("w") as stream:
        run = subprocess.run(
            [sys.executable, *flags, str(HERE / "util" / (stem + ".py")), *arguments],
            stdout=stream, stderr=subprocess.STDOUT,
        )
    if run.returncode:
        raise RuntimeError(f"component exit {run.returncode}; read {log.relative_to(HERE)}")


def certify_summary(stem):
    if stem not in {"negative_five_templates", "cycle_deletion", "rational_cycles"}:
        return
    data = json.loads((OUT / (stem + ".json")).read_text())
    key = "uncertified_families" if stem == "negative_five_templates" else "uncertified"
    if data[key] or data["hits"]:
        raise ValueError("a retained template is not uniformly forward-paid")
    rows = data["stats"].values() if isinstance(data["stats"], dict) else data["stats"]
    if any(row["cap"] for row in rows):
        raise ValueError("a finite template classification exhausted its cap")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    for stem, description in CASES:
        try:
            execute(stem)
            certify_summary(stem)
        except (OSError, RuntimeError, ValueError, KeyError) as error:
            checker.check(description, False, str(error))
        else:
            checker.check(description, True)
    for i, w, clock, depth in [(11, 241274545, 20, 44),
                               (11, 241274545, 28, 54),
                               (14, 50912252195, 39, 54)]:
        label = f"inverse_i{i}_c{clock}_d{depth}"
        output = OUT / (label + ".json")
        try:
            execute("inverse_depth", ["--i", str(i), "--w", str(w),
                    "--clock", str(clock), "--depth", str(depth),
                    "--output", str(output)], label)
            data = json.loads(output.read_text())
            if i == 11 and data["best"]["Q"] != data["original_rank"]:
                raise ValueError("fixed i11 exclusion changed")
            if i == 14 and data["first_hit"]["Q"] * 4 != data["original_rank"]:
                raise ValueError("fixed i14 quarter witness changed")
        except (OSError, RuntimeError, ValueError, KeyError) as error:
            checker.check(label + ": complete bounded inverse tree", False, str(error))
        else:
            checker.check(label + ": complete bounded inverse tree", True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
