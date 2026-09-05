#!/usr/bin/env python3
"""Entry point: runs the exact identity-chain driver and its separate
verifier from util/ into a temporary directory (no outputs are committed)
and exits 0 only if the recorded figures reproduce -- the parity-itinerary,
forced-bit, and direct-enumeration counts (V_1, V_2) = (52,0), (719,10),
(327,1), (2301,16) at the four enumerable decided rows, the W-set
intersection identities |W meet 2^S W| = |W meet 3^Delta W| = |V_2|, the
genesis residues (38922 at 46075), and the ten 46075 witnesses checked
individually both ways."""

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
    with tempfile.TemporaryDirectory(prefix="fibre-itinerary-evidence-") as raw:
        cert = Path(raw) / "certificate.json"
        run([sys.executable, str(UTIL / "driver.py"), "--certificate", str(cert)])
        run([sys.executable, str(UTIL / "verify.py"), str(cert)])
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
