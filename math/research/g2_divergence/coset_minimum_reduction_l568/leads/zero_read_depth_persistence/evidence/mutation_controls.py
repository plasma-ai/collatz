#!/usr/bin/env python3
"""Planted mutation controls for the RESOLVE depth battery.

Each named mutation flips one deliberately mutable joint of the stated
rule inside depth_census.py and must make its detecting leg FAIL (exit
nonzero with the expected check among the failures); the unmutated
baseline legs must PASS.  A mutation that survives is a dead check and
fails this driver.

  threshold_v7     dip threshold 2^7 B < D instead of 2^6 B < D (kills
                   the 151 counted reads whose carry sits in [D/128, D/64))
  drop_parity      dips ignore the parity clause (even carries dip)
  sheet_collapse   every keyhole base reported as plus (twin folded in)
  base_sign        the base loses its sign: b = [+X]_D instead of [-X]_D
                   (the sign-site falsifier; B_{A-1} becomes 1, not D-1)
  recurrence_skip  odd carries halve without the +D lift (the closed-form
                   identity B_h = [b 2^{-h}]_D must catch it)
  gap_le_7         set-bit gaps of 7 admitted into the gap family
  designated_only  the all-visits recount silently counts designated
                   visits only (the 92-vs-83 quantifier collapse)

Exit-bound: prints `DEPTH MUTATION CONTROLS: PASS killed=6/6` on success,
nonzero otherwise.  Stdlib only.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BATTERY = os.path.join(HERE, "depth_census.py")

# mutation -> (cheapest detecting leg, a check-name fragment that must die)
CASES = {
    "threshold_v7": ("census", "reading-thread count"),
    "drop_parity": ("census", "zero-read admissible count"),
    "sheet_collapse": ("census", "zero-by-top-sheet split"),
    "base_sign": ("census", "q=3072 C5 rows"),
    "recurrence_skip": ("census", "carry recurrence equals closed form"),
    "gap_le_7": ("gap", "gap<=6 parameter count"),
    "designated_only": ("lega", "ALL-VISITS quantifier"),
}
BASELINE_LEGS = ["census", "lega", "gap"]


def run(leg: str, mutate: str | None) -> tuple[int, str]:
    cmd = [sys.executable, BATTERY, "--leg", leg]
    if mutate:
        cmd += ["--mutate", mutate]
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-baseline", action="store_true",
                    help="baseline already demonstrated by a fresh full run")
    args = ap.parse_args()
    failures = []

    if not args.skip_baseline:
        for leg in BASELINE_LEGS:
            rc, out = run(leg, None)
            ok = rc == 0 and f"BATTERY[{leg}]: PASS" in out
            print(f"[{'ok' if ok else 'FAIL'}] baseline leg {leg}: exit={rc}")
            if not ok:
                failures.append(f"baseline:{leg}")

    killed = 0
    for name, (leg, fragment) in CASES.items():
        rc, out = run(leg, name)
        died = rc != 0
        named = any(fragment in line and "FAIL" in line
                    for line in out.splitlines())
        ok = died and named
        killed += ok
        print(f"[{'ok' if ok else 'FAIL'}] mutation {name}: exit={rc} "
              f"expected-dead-check={'named' if named else 'MISSING'} "
              f"('{fragment}')")
        if not ok:
            failures.append(name)

    status = "PASS" if not failures else "FAIL"
    print(f"DEPTH MUTATION CONTROLS: {status} killed={killed}/{len(CASES)} "
          f"failures={failures if failures else 'none'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
