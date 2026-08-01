#!/usr/bin/env python3
"""Entry point: runs the folding-fence driver and its separate verifier
from util/ into a temporary directory (no outputs are committed) and
exits 0 only if the recorded fence figures reproduce -- the two
artificial-modulus fold exhibits (V_1 = V_2 = 2^Delta - 1 at
q = 2^17 - 1 and q = 2^22 - 1, with the factor-local grading 2, 6, 6, 8
at local orders 2, 11, 11, 22), the exhaustive L <= 8 census (75
primitive supercritical patterns with M > 1, zero full-fold hits), and
the fourteen-row fold audit (order certificates and
|F_2 mod ord_q(2)| = 2L at every decided row)."""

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
    with tempfile.TemporaryDirectory(prefix="folding-fence-evidence-") as raw:
        cert = Path(raw) / "certificate.json"
        run([sys.executable, str(UTIL / "fence_driver.py"),
             "--certificate", str(cert)])
        run([sys.executable, str(UTIL / "fence_verify.py"), str(cert)])
    print("ALL CHECKS PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
