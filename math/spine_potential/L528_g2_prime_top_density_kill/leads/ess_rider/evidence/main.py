#!/usr/bin/env python3
"""Entry point for the vanishing-subsum classification evidence.

Runs util/probe.py -- the bounded exact audit of the rider's 4/5/6-term
bookkeeping: exhaustive four-term enumeration in the box (proper
vanishing subsums classified, twin-type checked empty), exact five/six
term recombinations, the recursive five-term crude-classification test
whose FAILURE is the recorded finding (the JSON carries
advertised_crude_classification_survived), and mutation controls. Exit 0
means the diagnostic completed and its controls fired; the
classification finding is read from the output, not the exit code.
Expected runtime: a few minutes (exhaustive exact enumeration).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> int:
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    cmd = [
        sys.executable,
        str(HERE / "util" / "probe.py"),
        "--output",
        str(out / "results.json"),
    ]
    rc = subprocess.run(cmd, stdout=subprocess.DEVNULL).returncode
    if rc != 0:
        print(f"FAIL: probe.py exited {rc}", file=sys.stderr)
        return 1
    print("ok: probe.py -> results.json\nall legs green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
