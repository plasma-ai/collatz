#!/usr/bin/env python3
"""Entry point: runs the two-leg exact driver and its separate verifier from
util/ into a temporary directory (no outputs are committed) and exits 0 only
if the recorded figures reproduce -- the mixed primitive conductors 7153 and
1015513 with their corrected boundary gaps, the 80/88 aggregate versus 88/88
structural deletion-mutation pair, and the 475-head generic-demand census
with its 330-value argmin spectrum."""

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
    with tempfile.TemporaryDirectory(prefix="import-frontier-evidence-") as raw:
        cert = Path(raw) / "certificate.json"
        run([sys.executable, str(UTIL / "driver.py"), "--certificate", str(cert)])
        run([sys.executable, str(UTIL / "verify.py"), str(cert)])
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
