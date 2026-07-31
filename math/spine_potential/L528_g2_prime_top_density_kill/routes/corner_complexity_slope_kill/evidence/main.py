"""Evidence driver: re-run the exact verification suite and assert the
decisive markers (identity checks all PASS, the effective
exclusion-index table, the periodic sign-contradiction)."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

MARKERS = [
    "ALL CHECKS COMPLETE",
    "seed budget 2^64: certified exclusion index K = 74",
    "seed budget 2^128: certified exclusion index K = 145",
    "in-block peak <= (9 X_k + 5)/4 on all blocks: PASS",
    "envelope x_n+1 <= (3/2) z_0 2^(Delta_max+E) + 4 along the chain: PASS",
    "2-adic partial sums converge to -z* (= the would-be seed, negative rational): PASS",
]


def main() -> int:
    proc = subprocess.run(
        [sys.executable, str(HERE / "util" / "verify.py")],
        capture_output=True, text=True, timeout=1200,
    )
    out = proc.stdout
    for marker in MARKERS:
        assert marker in out, f"missing marker: {marker!r}"
    assert "FAIL" not in out, "verification suite reported a FAIL line"
    print("corner_complexity_slope_kill evidence: all decisive markers present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
