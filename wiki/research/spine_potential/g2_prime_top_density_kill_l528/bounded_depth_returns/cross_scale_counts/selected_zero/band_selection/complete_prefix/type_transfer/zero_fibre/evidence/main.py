"""Exact finite evidence for complete carries and scoped repairs.

Regenerate complete CRT bands 12,18,27,40,60; test the normalized decoder,
all signed cross terms, post-resolution damping, retained false candidates,
ordinary power-expression families and globally pd excursion witnesses.
Integer and Fraction arithmetic certify these finite obligations; floating
exponent values in the CRT diagnostic are descriptive only. No uniform count,
P5 exclusion, unrestricted-H2 bridge or independent review is supplied.
Dependencies: Python standard library and the repository tools.Checker.
Run: uv run --no-sync python <this evidence directory>/main.py
Expected runtime: under two minutes; quick mode retains full coverage.
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

from tools import Checker, evidence_parser


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print("Full finite coverage retained.", flush=True)
    here = Path(__file__).resolve().parent
    util = here / "util"
    output = here / "output"
    output.mkdir(exist_ok=True)
    fresh = Path(tempfile.mkdtemp(prefix="zero_", dir=output))
    env = dict(os.environ, P5_ZERO_FIBRE_OUTPUT=str(fresh))
    checker = Checker()
    # path_resolution consumes only this invocation's freshly generated CRT data.
    for name in ("crt_geometry", "path_resolution", "repair_tests",
                 "normalized_carry", "finite_prefix_family", "check_coverage"):
        started = time.monotonic()
        log = fresh / (name + ".log")
        print("Checking " + name, flush=True)
        with log.open("w") as stream:
            result = subprocess.run(
                [sys.executable, "-O", str(util / (name + ".py"))],
                env=env, stdout=stream, stderr=subprocess.STDOUT, check=False)
        checker.check(name, result.returncode == 0,
                      f"Exit {result.returncode}; details in {log}")
        print(f"Elapsed seconds: {time.monotonic()-started:.2f}", flush=True)
        if result.returncode:
            print(log.read_text(), flush=True)
            return checker.finish()
    coverage = json.loads((fresh / "coverage.json").read_text())
    print(json.dumps(coverage, sort_keys=True), flush=True)
    print("Disposable output:", fresh, flush=True)
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
