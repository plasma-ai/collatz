#!/usr/bin/env python3
"""Entry point: runs the split-scale driver and its separate verifier
from util/ into a temporary directory (no outputs are committed) and
exits 0 only if the recorded figures reproduce -- the exact unit and
dlog-profile identities (s mod 2^15 = 11 = Delta + r at the 46075 row),
Lemma W's bijection premise, the factorization identity at twenty
direct-summation frequencies, and the measured split-scale figures
(fair-share ratio 1.044 twisted vs 102.9 untwisted, bottom factor fair
to four significant figures, correlation rho 0.949)."""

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
    with tempfile.TemporaryDirectory(prefix="split-scale-evidence-") as raw:
        cert = Path(raw) / "certificate.json"
        run([sys.executable, str(UTIL / "driver.py"), "--certificate", str(cert)])
        run([sys.executable, str(UTIL / "verify.py"), str(cert)])
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
