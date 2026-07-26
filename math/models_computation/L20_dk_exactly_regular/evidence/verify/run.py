#!/usr/bin/env python3
"""Entry point for the second-route check: runs the frozen L20
checker (third comparator semantics + own Moore minimization) at its
committed scope -- automata k = 1..18, legs E/O/X/S/M/H -- in a
scratch cwd. The checker carries its own exit discipline (exit 0 =
all legs pass), so this wrapper only relocates the run."""

import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

if __name__ == "__main__":
    scratch = tempfile.mkdtemp(prefix="l20_verify_")
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, "l20_check.py")],
        cwd=scratch, capture_output=True, text=True)
    sys.stdout.write(proc.stdout)
    sys.exit(proc.returncode)
