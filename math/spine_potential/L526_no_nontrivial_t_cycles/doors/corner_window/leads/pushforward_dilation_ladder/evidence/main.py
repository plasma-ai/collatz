#!/usr/bin/env python3
"""Evidence driver for the pushforward_dilation_ladder lead.

Runs all four engines and exits 0 only if all do:

* `dilation_wall.py` -- the corrected ladder, the exact corner factor-mismatch
  certificate (max overlap 67 of 91, at least 24 unmatched per side, 176
  candidate dilations, 887,166 extra-congruence rows excluded), the 15-cell
  analogue battery, the inhabited twins, and the four mandatory
  verdict-flipping controls;
* `weight_wall.py` -- the weight-agnostic enlargement: both carry bit-splits and
  the 2-3 shuffle relation for arbitrary weights, the m=5 cousin-rig
  counter-models (the sharp one at (A,K)=(7,3), which carries two genuinely
  nontrivial cycles with minima {13,17}, and the trivial-cycle one at (5,2)),
  and the discriminating empty-cell control;
* `currency_probe.py` -- the pre-kill of the obvious payer: the scarcity
  statement C(A,K) < Delta ==> N(0) = 0 is false at the base-3 calibration cell
  (4,2), so scarcity alone cannot be the separating currency;
* `resolve_checks.py` -- the third independent implementation of the corner
  certificate, the free-ring formal proof of the bit-split/shuffle identities,
  the instrument-inside-the-class interpretation at uniform cells of both rigs,
  and the (7,3)/(21,9) cousin-rig censuses.

Terminal line on success: `status=pass`.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    out = HERE / "output"
    out.mkdir(parents=True, exist_ok=True)
    failures = []
    for script, argv in (("dilation_wall.py", [str(out)]), ("weight_wall.py", []),
                         ("currency_probe.py", []), ("resolve_checks.py", [])):
        print(f"\n===== {script} =====", flush=True)
        proc = subprocess.run([sys.executable, str(HERE / script), *argv],
                              check=False)
        if proc.returncode != 0:
            failures.append(script)
    print(f"\nengines_failed={len(failures)}", flush=True)
    for name in failures:
        print("  FAILED:", name, flush=True)
    print("status=" + ("pass" if not failures else "fail"), flush=True)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
