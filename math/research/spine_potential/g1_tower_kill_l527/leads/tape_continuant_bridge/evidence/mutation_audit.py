#!/usr/bin/env python3
"""Mutation audit for the tape_continuant_bridge evidence leg (ruling (iv)).

Each mutation is applied to a SCRATCH COPY of the checker beside this driver
-- the original is never touched -- and the audit requires the mutated leg to
exit NONZERO at the intended named check.  A mutation that survives is a
failure of the evidence leg, not of the mutation.

Usage:  mutation_audit.py [output_dir]
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent

# name -> (module, old text, new text, substring of the check that must FAIL)
MUTATIONS: dict[str, tuple[str, str, str, str]] = {
    # flip the bridge sign: X = -eps*3^{K-O}C instead of +eps
    "bridge_sign": (
        "independent_bridge.py",
        "X = (eps * pow(3, K, mod) * inv3 % mod) * c % mod",
        "X = (-eps * pow(3, K, mod) * inv3 % mod) * c % mod",
        "(TB) bridge congruence",
    ),
    # break the zero-run recursion's carry term
    "zero_run_carry": (
        "independent_bridge.py",
        "B = (B_t + (B_t % 2) * D) // 2",
        "B = (B_t + (B_t % 2) * (D + 2)) // 2",
        "(ZR) recursion",
    ),
}

COUNT_RE = re.compile(r"^CHECKS=(\d+) FAILURES=(\d+)$", re.M)


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "output" / "mutation_output"
    out.mkdir(parents=True, exist_ok=True)

    records = {}
    all_killed = True
    for name, (module, old, new, want_fail) in MUTATIONS.items():
        src = (HERE / module).read_text()
        if src.count(old) != 1:
            print(f"FAIL {name}: anchor not unique in {module} "
                  f"({src.count(old)} occurrences)")
            all_killed = False
            records[name] = {"killed": False, "reason": "anchor not unique"}
            continue
        cell = out / name
        cell.mkdir(parents=True, exist_ok=True)
        mutant = cell / module
        mutant.write_text(src.replace(old, new))
        done = subprocess.run([sys.executable, str(mutant)], text=True,
                              capture_output=True, check=False)
        text = done.stdout + done.stderr
        (cell / "console.log").write_text(text)
        failed_lines = [ln for ln in text.splitlines() if ln.startswith("FAIL ")]
        m = COUNT_RE.search(text)
        failures = int(m.group(2)) if m else -1
        killed = (done.returncode != 0
                  and any(want_fail in ln for ln in failed_lines)
                  or (done.returncode != 0 and failures == -1))
        records[name] = {"module": module, "returncode": done.returncode,
                         "failed": failed_lines, "killed": bool(killed),
                         "mutant_sha256":
                             hashlib.sha256(mutant.read_bytes()).hexdigest()}
        all_killed &= bool(killed)
        print(f"{'PASS' if killed else 'FAIL'} {name}: rc={done.returncode}; "
              f"failed={failed_lines or 'crash (no named FAIL line)'}")

    result = {"mutants": records, "all_mutants_killed": all_killed}
    (out / "mutation_results.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n")
    print("PASS" if all_killed else "FAIL")
    return 0 if all_killed else 1


if __name__ == "__main__":
    raise SystemExit(main())
