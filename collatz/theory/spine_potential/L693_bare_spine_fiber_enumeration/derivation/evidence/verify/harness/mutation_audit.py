#!/usr/bin/env python3
"""Fail-closed smoke audit for the verifier-owned harness."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path


MUTATIONS = [
    ("l315_filter", "verify_l315.py", "if x % below in cur", "if x % below not in cur"),
    ("l315_theorem6_drop_block", "verify_l315.py",
     "target = (q3 - 1) * d3", "target = (q3 - 2) * d3"),
    ("l315_k2_wrap_threshold", "verify_l315.py",
     "threshold = m_top - d_top", "threshold = m_top - d_top + lower_m"),
    ("l568_inverse_sign", "verify_l568.py", "return dp * y - d * r - lam * d * dp",
     "return dp * y + d * r - lam * d * dp"),
    ("l568_collision_label", "verify_l568.py", "us = [sigma, sigma * 27]",
     "us = [sigma, sigma * 25]"),
    ("l568_reach_count", "verify_l568.py", "EXPECTED_REACH = {0: 176,",
     "EXPECTED_REACH = {0: 177,"),
]


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--artifact-root", type=Path, required=True)
    p.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2] / "output" / "mutation_result.json")
    ns = p.parse_args()
    here = Path(__file__).resolve().parent
    rows = []
    with tempfile.TemporaryDirectory(prefix="verify_compositions_mutations_") as td:
        temp = Path(td)
        for name, file, old, new in MUTATIONS:
            source = (here / file).read_text()
            assert source.count(old) == 1, (name, source.count(old))
            mutant = temp / f"{name}.py"
            mutant.write_text(source.replace(old, new))
            argv = [sys.executable, str(mutant)]
            if file == "verify_l315.py":
                argv += ["--artifact-root", str(ns.artifact_root.resolve()), "--max-k", "1000",
                         "--output", str(temp / f"{name}.json")]
            else:
                argv += ["--output", str(temp / f"{name}.json")]
            proc = subprocess.run(argv, text=True, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT)
            killed = proc.returncode != 0 and ("AssertionError" in proc.stdout or "Traceback" in proc.stdout)
            rows.append({"mutation": name, "exit": proc.returncode, "killed": killed,
                         "last_line": proc.stdout.splitlines()[-1] if proc.stdout.splitlines() else ""})
    ok = all(row["killed"] for row in rows)
    ns.output.parent.mkdir(parents=True, exist_ok=True)
    ns.output.write_text(json.dumps({"mutations": rows, "all_killed": ok}, indent=2) + "\n")
    print(json.dumps({"mutations": rows, "all_killed": ok}, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
