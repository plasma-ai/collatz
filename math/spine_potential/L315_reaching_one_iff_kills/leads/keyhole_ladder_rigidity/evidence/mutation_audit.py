#!/usr/bin/env python3
"""Scratch-copy mutation audit for evidence/main.py.

Every mutation here edits the *machinery* -- the lift-count law, the interval
intersection, the numerator reduction, the lift index, the carry criterion --
rather than an expected constant, so a kill proves the computation is
exercised, not merely that an assertion compares against something.  A
successful audit requires a nonzero exit with the named check among the
reported failures.  The original driver is never edited.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = (
    {
        "name": "lift-count-law",
        "old": "return r, i, self.q + (1 if r < self.s else 0)",
        "new": "return r, i, self.q",
        "failure": "predicted fiber == actual fiber",
    },
    {
        "name": "interval-intersection-lower",
        "old": "lo = -i if lo is None else max(lo, -i)",
        "new": "lo = -i if lo is None else min(lo, -i)",
        "failure": "predicted fiber == actual fiber",
    },
    {
        "name": "interval-intersection-upper",
        "old": "hi = ell - 1 - i if hi is None else min(hi, ell - 1 - i)",
        "new": "hi = ell - i if hi is None else min(hi, ell - i)",
        "failure": "predicted fiber == actual fiber",
    },
    {
        "name": "numerator-reduction",
        "old": "xhat = (self.d * r_a) % 2**self.a",
        "new": "xhat = self.d * r_a",
        "failure": "predicted fiber == actual fiber",
    },
    {
        "name": "lift-index",
        "old": "r, i = xhat % self.d, xhat // self.d",
        "new": "r, i = xhat % self.d, xhat // self.d + 1",
        "failure": "predicted fiber == actual fiber",
    },
    {
        "name": "carry-criterion",
        "old": "if (r0 % 2**s) + ell - 1 >= 2**s:",
        "new": "if (r0 % 2**s) + ell - 1 > 2**s:",
        "failure": "#ambiguous residues == carry count",
    },
    {
        "name": "ladder-condition",
        "old": "holds = (lo.q + 1) + (hi.q + 1) - 2 < 2**lo.a",
        "new": "holds = (lo.q + 1) + (hi.q + 1) - 2 < 2**lo.a + 16",
        "failure": "(LC) fails only at the degenerate D=1 rung",
    },
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).with_name("mutation_results.json"))
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = Path(__file__).with_name("main.py").read_text()
    results, overall = [], True
    for mutation in MUTATIONS:
        if source.count(mutation["old"]) != 1:
            print(f"{mutation['name']}: source anchor is not unique")
            return 2
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "main.py"
            target.write_text(source.replace(mutation["old"], mutation["new"]))
            proc = subprocess.run([sys.executable, str(target)],
                                  capture_output=True, text=True, timeout=600)
        killed = proc.returncode != 0 and mutation["failure"] in proc.stdout
        overall &= killed
        results.append({"mutation": mutation["name"], "exit": proc.returncode,
                        "killed": killed})
        print(f"MUTATION {mutation['name']}: {'KILLED' if killed else 'SURVIVED'}")
    args.output.write_text(json.dumps(results, indent=2) + "\n")
    if not overall:
        print("MUTATION AUDIT FAILED")
        return 1
    print(f"ALL {len(MUTATIONS)} MUTATIONS KILLED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
