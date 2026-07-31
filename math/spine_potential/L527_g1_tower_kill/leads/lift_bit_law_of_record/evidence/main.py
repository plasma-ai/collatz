#!/usr/bin/env python3
"""Aggregating entry point for the lift-bit law-of-record evidence.

Runs the three checker legs beside this file and fails unless every leg
exits 0 AND prints its all-green FAILURES=0 line (one leg reports only by
its printed line, so the printed output is the gate, not the exit code):

  independent_converge_check.py      -- independent re-derivation of the
                                        dictionary, cosets and forcing
                                        fragment from the displayed rules
                                        (shares no code with the two
                                        checkers below);
  lift_bit_grammar_check.py          -- the original grammar battery:
                                        4,000 real orbits, the 28,133
                                        positive-clearance pd anchors,
                                        3,000 letters of each cell word,
                                        two mutation controls;
  independent_forced_window_audit.py -- brute-force parity-vector
                                        enumeration (never the
                                        inverse-cylinder formula) against
                                        the candidate formulas on every
                                        word of lengths 1..12.

Each leg's stdout is echoed and preserved under output/<leg>_run.log; the
two legs that write JSON write it to output/<leg>_results.json. Exact
integer arithmetic; no third-party imports. Expected runtime: a few
minutes.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGS = [
    # (script, log name, results json name or None)
    ("independent_converge_check.py", "independent_converge_check.log", None),
    ("lift_bit_grammar_check.py", "lift_bit_grammar_run.log",
     "lift_bit_grammar_results.json"),
    ("independent_forced_window_audit.py", "independent_forced_window_run.log",
     "independent_forced_window_results.json"),
]


def main() -> int:
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    for leg, log_name, results_name in LEGS:
        cmd = [sys.executable, leg]
        if results_name is not None:
            cmd.append(str(Path("output") / results_name))
        print(f"== {leg}", flush=True)
        proc = subprocess.run(cmd, cwd=HERE, stdout=subprocess.PIPE, text=True)
        (out / log_name).write_text(proc.stdout)
        print(proc.stdout, end="")
        if proc.returncode != 0 or "FAILURES=0" not in proc.stdout:
            print(f"FAIL: {leg} exited {proc.returncode} or is not all-green",
                  file=sys.stderr)
            return 1
        print(f"ok: {leg} -> {log_name}")
    print("all legs green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
