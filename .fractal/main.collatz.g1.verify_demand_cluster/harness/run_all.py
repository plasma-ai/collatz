#!/usr/bin/env python3
"""Run every independent demand-cluster verifier leg."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
LEGS = (
    ("leg_c0chain.py", False),
    ("leg_propw.py", False),
    ("leg_psilock.py", False),
    ("leg_thmq.py", False),
    ("leg_fidelity_transcription.py", True),
    ("leg_thmacd.py", True),
    ("leg_s1_undercut.py", True),
    ("leg_s2_l614.py", True),
    ("leg_s3_posttape.py", True),
    ("leg_s4_clearwall.py", True),
    ("leg_s5_propdelta.py", True),
)


def main() -> int:
    failures = 0
    root = Path.cwd().resolve()
    for leg, needs_root in LEGS:
        print(f"=== {leg} ===", flush=True)
        command = [sys.executable, str(HERE / leg)]
        if needs_root:
            command.extend(("--root", str(root)))
        completed = subprocess.run(command, check=False)
        if completed.returncode:
            failures += 1
            print(f"LEG_FAILURE {leg} returncode={completed.returncode}", flush=True)
    print(f"LEGS={len(LEGS)} FAILURES={failures}", flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
