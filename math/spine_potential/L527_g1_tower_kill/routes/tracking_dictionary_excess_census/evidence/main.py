#!/usr/bin/env python3
"""Aggregating entry point for the carry-seed alignment recurrence section.

Runs carry_seed_recurrence_laws.py beside this file: baseline must exit 0
(LEMMA Z closed form + append recursion + carry identity + sign law on all
32,767 words of length <= 14; the boundary/nested transfer and positive-term
hit laws plus the valuation law on the full pd stream of seeds 1..4095),
then each named mutation control must exit NONZERO (evidence-gating audit:
falsifying a law flips the run). Stdlib only, exact integers.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKER = "carry_seed_recurrence_laws.py"
MUTATIONS = ("n1_zero_carry_sign", "n2_nested_center", "n3_valuation_off_by_one")


def main() -> int:
    base = subprocess.run([sys.executable, str(HERE / CHECKER)],
                          stdout=subprocess.PIPE, text=True)
    print(base.stdout, end="")
    if base.returncode != 0:
        print("FAIL: baseline exited nonzero", file=sys.stderr)
        return 1
    for mut in MUTATIONS:
        proc = subprocess.run([sys.executable, str(HERE / CHECKER), mut],
                              stdout=subprocess.PIPE, text=True)
        if proc.returncode == 0:
            print(f"FAIL: mutation control {mut} did not fire", file=sys.stderr)
            return 1
        print(f"mutation control fires: {mut}")
    print("CARRY-SEED RECURRENCE EVIDENCE: ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
