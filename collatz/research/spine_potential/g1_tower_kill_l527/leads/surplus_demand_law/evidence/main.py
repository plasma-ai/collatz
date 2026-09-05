#!/usr/bin/env python3
"""Aggregating entry point for the surplus-demand-law evidence.

Runs the five checker legs beside this file and fails unless every leg
exits 0 AND prints its all-green failures line (several legs report only
by their printed line, so the printed output is the gate, not the exit
code):

  block_height_check.py  -- the variable-block telescoping identity mod
                            powers of two and finite prefixes of the two
                            displayed geometric rays (prints its JSON;
                            all-green is "failures": 0);
  strata_and_rays.py     -- STRATA-2 rebuilt at block level and verified
                            exactly through level 22; the 8/5 and L614
                            rays' pd/clearance/DIV*/height clauses;
  mantissa_identity.py   -- Z_J = 2^{e_J} m_J and Phi_J <= 3(M+1) on
                            21,989 real-orbit (seed, J) pairs;
  surplus_demand.py      -- Delta_J >= d_J - c on 38,987 real-orbit
                            blocks plus the three named rays;
  virtual_lock.py        -- the self-audit's exact identities and the
                            virtual-LOCK firing comparison.

Each leg's stdout is echoed and preserved under output/<leg>_run.log; the
leg that writes JSON writes it to output/block_height_results.json.
Integer/rational arithmetic on every claim-bearing decision; floats in
report lines only. The gate rejects any FAIL line and requires the LAST
failures marker all-green. No third-party imports. Expected runtime:
a few minutes.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGS = [
    # (script, log name, results json name or None, all-green line)
    ("block_height_check.py", "block_height_run.log",
     "block_height_results.json", '"failures": 0'),
    ("strata_and_rays.py", "strata_and_rays.log", None, "FAILURES=0"),
    ("mantissa_identity.py", "mantissa_identity.log", None, "FAILURES=0"),
    ("surplus_demand.py", "surplus_demand.log", None, "FAILURES=0"),
    ("virtual_lock.py", "virtual_lock.log", None, "FAILURES=0"),
]


def main() -> int:
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    for leg, log_name, results_name, green in LEGS:
        cmd = [sys.executable, leg]
        if results_name is not None:
            cmd.append(str(Path("output") / results_name))
        print(f"== {leg}", flush=True)
        proc = subprocess.run(cmd, cwd=HERE, stdout=subprocess.PIPE, text=True)
        (out / log_name).write_text(proc.stdout)
        print(proc.stdout, end="")
        # the gate (docket-#9 repair): exit 0, no FAIL line anywhere, and the
        # LAST failures marker all-green — a stale early "FAILURES=0" emitted
        # before a later report section must not pass a failing leg
        lines = proc.stdout.splitlines()
        fail_lines = [ln for ln in lines
                      if ln.lstrip().startswith(("FAIL ", "FAIL:"))]
        markers = [ln for ln in lines if "FAILURES=" in ln or '"failures"' in ln]
        if (proc.returncode != 0 or green not in proc.stdout or fail_lines
                or not markers or green not in markers[-1]):
            print(f"FAIL: {leg} exited {proc.returncode}, printed a FAIL line, "
                  f"or its final failures marker is not all-green",
                  file=sys.stderr)
            return 1
        print(f"ok: {leg} -> {log_name}")
    print("all legs green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
