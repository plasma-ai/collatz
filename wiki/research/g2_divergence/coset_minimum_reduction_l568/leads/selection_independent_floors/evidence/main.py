#!/usr/bin/env python3
"""Entry point: runs the exact slab/floor driver and its separate verifier
from util/ into a temporary directory (no outputs are committed) and exits 0
only if the recorded figures reproduce -- the (19,12) slab histogram (176 at
slab 0, exactly 28/1705 at every slab 9..60, replica floor 1689 bits), the
2|Lambda| cap, and the cardinality floors at (46,29) and (84,53)."""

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
    with tempfile.TemporaryDirectory(prefix="selection-floors-evidence-") as raw:
        cert = Path(raw) / "certificate.json"
        run([sys.executable, str(UTIL / "driver.py"), "--certificate", str(cert)])
        run([sys.executable, str(UTIL / "verify.py"), str(cert)])
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
