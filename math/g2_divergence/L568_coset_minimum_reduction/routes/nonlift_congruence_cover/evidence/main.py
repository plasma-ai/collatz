#!/usr/bin/env python3
"""Entry point: runs the exact cover driver and its separate verifier from
util/ into a temporary directory (no outputs are committed) and exits 0 only
if the recorded figures reproduce -- the (27,17) full-period partition at
multiplicity one over all four cosets, the 475-head Zone-II license census
with its deletion mutation, and the (19,12) five-class witness battery."""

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
    with tempfile.TemporaryDirectory(prefix="nonlift-cover-evidence-") as raw:
        cert = Path(raw) / "certificate.json"
        run([sys.executable, str(UTIL / "driver.py"), "--certificate", str(cert)])
        run([sys.executable, str(UTIL / "verify.py"), str(cert)])
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
