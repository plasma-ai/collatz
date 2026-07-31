#!/usr/bin/env python3
"""Entry point for the harmonic-mass bridge evidence.

Runs util/probe.py -- exact dip checks on three exact templates
(2267 checks), S_B suffix bookkeeping at B = 30/60/100, real-orbit
controls (zero S_B members), and the all-odd mutation control that must
convict omission of the reciprocal-divergence input (its partial sum
stays below the proved bound). The leg exits nonzero on any failed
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
