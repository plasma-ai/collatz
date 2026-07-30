#!/usr/bin/env python3
"""Entry point for the hop-cancellation-chain evidence.

Runs util/probe.py -- the exact bounded probe of ramp truncations and
the F4 block match: truncation residues reproduce parity letters,
contained F4 congruence checks pass on every guaranteed-complete hop,
ramp truncations sustain zero complete post-bitlength hops (mismatch
slack small and censored honestly), a seed-27 baseline calibrates the
harness as nonvacuous, and two mutation controls must fire. The leg
exits nonzero on any failed integrity assertion; this entry point
propagates it.
Expected runtime: under a minute (exact integer arithmetic).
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
