#!/usr/bin/env python3
"""Entry point for L594's evidence: the witness family and the exit census.

Two probes, both carried from the rank-1 door (their home of origin, where
the door's own census block still runs them):

  bar_currency_witness.py  the near-critical witness family: for
                           d = 6, 10, 20, 40, 80 the constructed seed's
                           first hop has gap 1, both endpoints globally pd,
                           and the exact bracket m_1 < m_0 < 4*m_1 (so
                           |Delta log2 m| < 2) — R-2's per-hop input.
  exit_price_probe.py      the exit census at its default bounds
                           (--seed-max 100000 --step-cap 500000): THEOREM U
                           and the cofactor identity on every anchor hop,
                           the regime/exit classification, schedules, and
                           mutations.

Beyond both probes' own green verdicts, this driver requires the census
counts R-1 cites on the full corpus to reproduce exactly from the probe's
results: 1,888,645 anchor hops with zero failures, 1,354,874 generalized
exits, the exit classification 790,842 / 197,827 / 366,205, and a firing
wrong-divisor (gcd | 2^g + 1) mutation. (The statement's 152,980-hop wild
sub-corpus stratification is a recorded census fact of the 3.4 exit
census; its corpus generation is not part of the committed probes.)

Deterministic, exact integers in every probe verdict. Expected runtime:
minutes, dominated by the census sweep. Exit 0 iff both probes are green
and every pinned count matches.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

PINNED_COUNTS = {
    "anchor_hops": 1_888_645,
    "generalized_exits": 1_354_874,
    "exit_class:g_ge_2_only": 790_842,
    "exit_class:joint": 197_827,
    "exit_class:bank_increase_g1": 366_205,
}


def main() -> int:
    here = Path(__file__).resolve().parent
    ok = True

    print("=== bar_currency_witness.py ===", flush=True)
    proc = subprocess.run([sys.executable, "bar_currency_witness.py"], cwd=here)
    print(f"=== bar_currency_witness.py exit {proc.returncode} ===", flush=True)
    ok = ok and proc.returncode == 0

    print("=== exit_price_probe.py (default census bounds) ===", flush=True)
    proc = subprocess.run([sys.executable, "exit_price_probe.py"], cwd=here)
    print(f"=== exit_price_probe.py exit {proc.returncode} ===", flush=True)
    ok = ok and proc.returncode == 0

    results_path = here / "exit_price_results.json"
    if results_path.exists():
        payload = json.loads(results_path.read_text())
        counts = payload.get("counts", {})
        for key, want in PINNED_COUNTS.items():
            got = counts.get(key)
            good = got == want
            print(f"{'PASS' if good else 'FAIL'}  pinned:{key} = {got} "
                  f"(expected {want})")
            ok = ok and good
        fires = payload.get("mutations", {}).get("wrong_divisor_plus", 0)
        good = fires > 0
        print(f"{'PASS' if good else 'FAIL'}  mutation:wrong_divisor_plus "
              f"fires={fires}")
        ok = ok and good
    else:
        print("FAIL  exit_price_results.json not written")
        ok = False

    print("RESULT", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
