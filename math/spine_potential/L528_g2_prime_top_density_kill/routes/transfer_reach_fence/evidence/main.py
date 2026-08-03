"""Evidence driver: re-run the reach-profile and prefix-exclusion
probes and assert the decisive markers (the 291-bit reach ceiling with
collapse, and the L567 depth-equality refinement with zero
violations)."""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(script: str) -> str:
    proc = subprocess.run(
        [sys.executable, str(HERE / "util" / script)],
        capture_output=True, text=True, timeout=1200,
    )
    assert proc.returncode == 0, f"{script} exited {proc.returncode}"
    return proc.stdout


def main() -> int:
    reach = run("reach_profile.py")
    assert "best reach over probed K (bits of seed): 291" in reach, \
        "reach ceiling marker missing"
    last_rows = [ln for ln in reach.splitlines() if ln.startswith("500 ")]
    assert last_rows and int(last_rows[0].split()[-1]) < 0, \
        "reach collapse at K=500 not negative"
    prefix = run("prefix_exclusion.py")
    assert "pairs checked: 408 violations: 0" in prefix, \
        "L567 refinement marker missing"
    print("transfer_reach_fence evidence: all decisive markers present")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
