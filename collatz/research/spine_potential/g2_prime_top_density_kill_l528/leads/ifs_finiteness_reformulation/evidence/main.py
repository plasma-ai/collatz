#!/usr/bin/env python3
"""Covering-certificate evidence for the IFS-finiteness reformulation.

Three legs, run in sequence (each exact integer arithmetic, no floats in any
assertion):

  1. util/probe.py — price-then-construct-then-verify: traverses the exact
     cylinder tree of the IFS {(8z-4)/9, (16z-8)/27} over [4, 2^60], counts
     the would-be prefix-free leaves (ceiling 10^6), and only on a
     below-ceiling price emits and self-verifies a congruence-cylinder
     certificate excluding every integer in range from the attractor.
     Expected: 324,156 leaves, max depth 25.
  2. util/audit.py — implementation-independent verifier: reconstructs every
     residue from the finite deposit ledger (never the constructor's
     formulas), re-executes the forward block recurrence on every leaf, and
     checks leaf disjointness plus the exact tiling of all code-prefix
     units, and compares the SHA-256 of the computed certificate stream
     with its expected value.
  3. util/twin_control.py — sign-site control: the plus-lane all-zero
     cylinder dies (first misses [4, 2^60] at depth 21) while the twin
     (3x-1) all-zero cylinder is +4 mod 8^j at every depth and never dies —
     the mechanism does not falsely exclude the inhabited twin attractor.

Exit 0 = all three legs green. Expected runtime: under a minute (the
audit leg dominates). --quick runs the same legs over [4, 2^40] without
the full-range expected values (~seconds).

This is tier-0 lead evidence for a finite interval only: it proves nothing
about L528 outside the bounded computation.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"

FULL_UPPER = 2**60
# SHA-256 of the computed certificate stream (uncompressed JSONL) over
# [4, 2^60]; a digest of the run's own output.
FULL_SHA = "26fa495a5c5f4d1d1347919331db9255850f245acef765af3b9607165298acd1"
FULL_LEAVES = 324156
FULL_MAX_DEPTH = 25
QUICK_UPPER = 2**40


def run(leg: list[str]) -> None:
    print("+", " ".join(leg), flush=True)
    subprocess.run([sys.executable] + leg, check=True, cwd=HERE)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true",
                    help="bounded [4, 2^40] run without full-range expected values")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)

    upper = QUICK_UPPER if args.quick else FULL_UPPER
    run(["util/probe.py", "--outdir", str(OUT), "--lower", "4",
         "--upper", str(upper), "--start-depth", "12", "--max-depth", "64",
         "--leaf-ceiling", "1000000", "--node-ceiling", "5000000",
         "--timeout-seconds", "3300"])

    cert = OUT / "certificate.jsonl.gz"
    audit = ["util/audit.py", "--certificate", str(cert), "--lower", "4",
             "--upper", str(upper), "--max-rows", "400000",
             "--timeout-seconds", "600",
             "--output", str(OUT / "audit.json")]
    if not args.quick:
        audit += ["--expected-sha256", FULL_SHA,
                  "--expected-leaves", str(FULL_LEAVES),
                  "--expected-max-depth", str(FULL_MAX_DEPTH)]
    else:
        with gzip.open(cert, "rb") as fh:
            data = fh.read()
        audit += ["--expected-sha256", hashlib.sha256(data).hexdigest(),
                  "--expected-leaves",
                  str(sum(1 for line in data.splitlines() if line.strip())),
                  "--expected-max-depth",
                  str(max(json.loads(line)["depth"]
                          for line in data.splitlines() if line.strip()))]
    run(audit)

    run(["util/twin_control.py", "--max-depth", "64", "--upper", str(upper),
         "--output", str(OUT / "twin_control.json")])

    print("ALL LEGS GREEN (finite-interval evidence only; no L528 conclusion)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
