#!/usr/bin/env python3
"""Entry point: runs the exact r-shadow driver and its separate verifier from
util/ into a temporary directory (no outputs are committed) and exits 0 only
if the recorded figures reproduce -- the shadow identity over all 61,380
service cells at (19,12), the replica rotation with its fiber-rigid
zero-section carrying 3 of 4 witness minima, and the unit-multiplier ladder
coherence identity into (27,17)."""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
UTIL = HERE / "util"


def run(cmd: list[str]) -> None:
    cp = subprocess.run(cmd, text=True)
    if cp.returncode:
        raise SystemExit(cp.returncode)


def main() -> int:
    with tempfile.TemporaryDirectory(prefix="r-shadow-evidence-") as raw:
        cert = Path(raw) / "certificate.json"
        run([sys.executable, str(UTIL / "driver.py"), "--certificate", str(cert)])
        run([sys.executable, str(UTIL / "verify.py"), str(cert)])
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
