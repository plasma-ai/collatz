#!/usr/bin/env python3
# evidence: full
"""Multi-probe aggregator for the ESS-window route evidence.

Runs every probe leg and fails if any fails (multi-probe shape per the
corpus evidence contract).  The probes stay decoupled; each is runnable on
its own from its subdirectory.  Expected runtime: about fifteen minutes,
dominated by the extended probe's 188.8-million-point sweep.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
PROBES = (
    ("baseline_b0", HERE / "baseline_b0" / "main.py", False),
    ("extended_probe", HERE / "extended_probe" / "main.py", True),
    ("degenerate_tree", HERE / "degenerate_tree" / "main.py", True),
    ("conductor_monotonicity", HERE / "conductor_monotonicity" / "main.py", True),
    (
        "conductor_monotonicity_crosscheck",
        HERE / "conductor_monotonicity" / "crosscheck.py",
        True,
    ),
    ("powered_kill_test", HERE / "powered_kill_test" / "main.py", False),
    ("anchor_barrier", HERE / "anchor_barrier" / "main.py", False),
)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--output-dir",
        type=Path,
        default=HERE / "output",
        help="destination for sub-probe outputs (default: output/ beside aggregator)",
    )
    ns = ap.parse_args()
    for name, driver, redirects_output in PROBES:
        command = [sys.executable, str(driver)]
        if redirects_output:
            command.extend(["--output-dir", str(ns.output_dir / name)])
        proc = subprocess.run(command, check=False)
        if proc.returncode:
            print(f"ESS WINDOW AGGREGATOR FAIL: {name} exited {proc.returncode}", file=sys.stderr)
            return proc.returncode
    print(
        "ESS WINDOW AGGREGATOR PASS: baseline + extended probe + "
        "degenerate tree + conductor monotonicity + independent crosscheck + "
        "powered kill test + anchor barrier"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
