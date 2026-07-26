#!/usr/bin/env python3
"""Entry point for the second-route check: runs the frozen L494
checker in a scratch cwd and supplies the gate it lacks -- the
frozen script prints one JSON object of results and never exits
nonzero, so this wrapper parses the JSON and fails unless every
boolean-valued entry (clause checks, per-cell certificates, norm
extensions, mutation probes) is true. Exit 0 = green."""

import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    scratch = tempfile.mkdtemp(prefix="l494_verify_")
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "l434.py")],
        cwd=scratch, capture_output=True, text=True)
    if proc.returncode != 0:
        sys.stdout.write(proc.stdout)
        sys.stderr.write(proc.stderr)
        sys.exit(proc.returncode)
    out = json.loads(proc.stdout)
    flags = {k: v for k, v in out.items() if isinstance(v, bool)}
    bad = sorted(k for k, v in flags.items() if not v)
    print(f"l434 second route: {len(flags)} boolean checks, "
          f"{len(bad)} failed")
    for k in bad:
        print(f"   FAIL: {k}")
    sys.exit(1 if bad else 0)
