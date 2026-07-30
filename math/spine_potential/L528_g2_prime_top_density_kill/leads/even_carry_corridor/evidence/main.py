#!/usr/bin/env python3
"""Entry point for the even-carry-corridor evidence battery.

Runs util/probe.py -- the exact bounded battery: the U-clock identity
U_N * 2^N = U_0 * 3^{O_N} * Q_N and the cap Q_N^2 <= 2E+1 on real
orbits (endpoint identity/cap checks), exact dip-localization checks on
the mechanical CT word to N=4096, synthetic CT germs, and the two
mutation controls (an x=2 repetition must break the cap; an all-odd
control must grow U with Q=1). The leg exits nonzero on any failed
assertion; this entry point propagates it.
Expected runtime: under a minute (exact int/Fraction arithmetic).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    cmd = [
        sys.executable,
        str(HERE / "util" / "probe.py"),
        "--output",
        str(out / "results.json"),
    ]
    rc = subprocess.run(cmd, stdout=subprocess.DEVNULL).returncode
    if rc != 0:
        print(f"FAIL: probe.py exited {rc}", file=sys.stderr)
        return 1
    print("ok: probe.py -> results.json\nall legs green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
