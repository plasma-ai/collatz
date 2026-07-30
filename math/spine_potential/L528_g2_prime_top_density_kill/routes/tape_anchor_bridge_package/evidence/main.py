"""Evidence driver for the tape/anchor bridge package route.

Runs the exact-arithmetic bridge probe (util/bridge_probe.py):

- the affine bridge nu(w) = 2^{d_0} m_*(W) - 1 over every
  boundary-compatible periodic word of period <= 4 (including the twin
  constant word with (m, nu) = (-1, -5));
- both two-prime ladder congruences and nesting over structured
  prefixes to length 64;
- the periodization-semantics audit: literal repetition of the first N
  (d, g) pairs returns exactly when the terminal depth matches the
  restart depth (d_N = d_0), and never otherwise — the repair the route
  carries is part of the checked statement;
- two firing mutations (the -1 -> +1 bridge constant and the
  2^H - 3^D -> 2^H + 3^D denominator).

Exact Fraction/integer arithmetic throughout. Expected runtime: < 1 s.
Exit 0 = green.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"


def main() -> int:
    OUT.mkdir(exist_ok=True)
    proc = subprocess.run(
        [
            sys.executable,
            str(HERE / "util" / "bridge_probe.py"),
            "--max-period", "4",
            "--max-prefix", "64",
            "--output", str(OUT / "bridge_result.json"),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    (OUT / "bridge_probe.log").write_text(proc.stdout)
    print(proc.stdout[-2000:])
    if proc.returncode != 0:
        raise SystemExit(f"FAIL: bridge probe exited {proc.returncode}")
    print("ALL LEGS GREEN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
