#!/usr/bin/env python3
"""Run the reviewer's three legs for L585 and write their output.

Rerun from the repository root:
  .venv/bin/python wiki/theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/refutation_review_2/run.py

Writes output.txt beside this script (the concatenated leg output) and exits
0 only if every leg exits 0.  Standard library only.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGS = ("leg_antichains.py", "leg_sign.py", "leg_resolvent.py")


def main() -> int:
    chunks = []
    ok = True
    for leg in LEGS:
        done = subprocess.run([sys.executable, str(HERE / leg)],
                              capture_output=True, text=True)
        ok &= done.returncode == 0
        chunks.append(f"== {leg} (exit {done.returncode})\n"
                      f"{done.stdout}{done.stderr}")
    chunks.append("ALL REVIEWER LEGS PASSED\n" if ok else "REVIEWER LEG FAILURE\n")
    text = "".join(chunks)
    (HERE / "output.txt").write_text(text)
    print(text, end="")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
