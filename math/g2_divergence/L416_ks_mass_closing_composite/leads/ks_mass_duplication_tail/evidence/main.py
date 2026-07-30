#!/usr/bin/env python3
"""Evidence driver for the regular-variation floor + capacity-pinch record.

Runs the three exact suites in this directory, each standard-library-only
with every deciding comparison an exact Fraction/integer comparison:

  rv_check.py           the regularly-varying floor samples, the smooth
                        normalized counterexample coefficient (|H|/2 > C),
                        the lumpy step witness, and the level-20 gated-tree
                        toy with its candidate-gauge verdicts; writes
                        output/rv_results.json.
  sharpness_check.py    the mod-3 residue-modulated escape on both gates,
                        the clause-(6) failure of that witness, universal
                        maxitive vacuity, the 4/3 level-growth measurement,
                        and the lambda < 2^theta arithmetic.
  feasibility_check.py  the clause-(6) feasibility theorem's finite
                        certificates: DP = antichain-supremum
                        cross-validation, the explicit construction at three
                        lambda values, and the extracted violating
                        antichains (full tree, levels-vs-antichains
                        strictness, congruence proxy).

Exit 0 iff all three suites pass; each suite prints what it proved, and the
consolidated verdict lands in output/results.json.

Rerun (from this directory): python3 main.py
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SUITES = [
    ("rv_check", [sys.executable, str(HERE / "rv_check.py")],
     "all exact/interval assertions passed"),
    ("sharpness_check", [sys.executable, str(HERE / "sharpness_check.py")],
     "ALL EXACT ASSERTIONS PASSED"),
    ("feasibility_check", [sys.executable, str(HERE / "feasibility_check.py")],
     "ALL EXACT ASSERTIONS PASSED"),
]


def main() -> int:
    results = {}
    for name, cmd, sentinel in SUITES:
        proc = subprocess.run(cmd, capture_output=True, text=True)
        passed = proc.returncode == 0 and sentinel in proc.stdout
        results[name] = {
            "exit_code": proc.returncode,
            "sentinel_printed": sentinel in proc.stdout,
            "passed": passed,
        }
        print(f"--- {name}: {'PASS' if passed else 'FAIL'} "
              f"(exit {proc.returncode}) ---")
        print(proc.stdout, end="")
        if proc.stderr:
            print(proc.stderr, file=sys.stderr, end="")
    all_passed = all(r["passed"] for r in results.values())
    out = HERE / "output" / "results.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(
        {"suites": results, "all_passed": all_passed}, indent=2) + "\n")
    print(f"wrote {out}")
    print("ALL SUITES PASSED" if all_passed else "SUITE FAILURE")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
