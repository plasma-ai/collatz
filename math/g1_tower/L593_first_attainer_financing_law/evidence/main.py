#!/usr/bin/env python3
"""Entry point for L593's evidence: the three-face probe at the two bounds
of record.

Runs `probe_cluster.py` (exact integers, fail-loud, five mutation controls
that must fire) at the two exhaustive bounds this claim's card cites, and
requires, beyond the probe's own GREEN verdict, that the recorded totals
reproduce exactly:

  --seed-max 20000   423,390 anchor roles; 394,595 consecutive-pd pairs;
                     80,820 positive ledger stretches; 294,285 terminal
                     resets.
  --seed-max 100000  the adopting pass's clean-state re-run: 100,003 seeds;
                     2,381,300 anchor/hop checks; 4,287,291 L305 pairs;
                     453,676 ledger stretches; 1,624,692 terminal
                     localizations.

Deterministic, standard library only; expected runtime about ten seconds.
Exit 0 iff both runs are GREEN and every pinned count matches.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

RUNS: list[tuple[list[str], dict[str, int]]] = [
    (["--seed-max", "20000"],
     {"anchors": 423390, "pd_anchor_pairs": 394595,
      "ledger_stretches": 80820, "terminal_resets": 294285}),
    (["--seed-max", "100000"],
     {"anchors": 2381300, "hop_congruences": 2381300,
      "l305_pairs": 4287291, "ledger_stretches": 453676,
      "terminal_resets": 1624692}),
]


def main() -> int:
    here = Path(__file__).resolve().parent
    ok = True
    for args, pinned in RUNS:
        print(f"=== probe_cluster.py {' '.join(args)} ===", flush=True)
        proc = subprocess.run(
            [sys.executable, "probe_cluster.py", *args],
            cwd=here, capture_output=True, text=True)
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        if proc.returncode != 0:
            print(f"FAIL  probe exited {proc.returncode}")
            ok = False
            continue
        counts_line = next(
            (ln for ln in proc.stdout.splitlines() if ln.startswith("COUNTS ")),
            None)
        counts = json.loads(counts_line.removeprefix("COUNTS ")) if counts_line else {}
        for key, want in pinned.items():
            got = counts.get(key)
            good = got == want
            print(f"{'PASS' if good else 'FAIL'}  pinned:{key} = {got} "
                  f"(expected {want})")
            ok = ok and good
    print("RESULT", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
