#!/usr/bin/env python3
"""Scratch-copy mutation audit for the Fence 2/3 repair checker.

Usage: repair_mutation_audit.py [output_dir]
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
MUTATIONS = {
    "omit_identity_term": (
        "                rhs = (a - 1) * (n - 1) + (a + b - 1)",
        "                rhs = (a - 1) * (n - 1)",
        "C1 repaired modulus-1 identity",
    ),
    "invent_totalization_bridge": (
        "    totalization_bridge = False",
        "    totalization_bridge = True",
        "C3 partial-OLOA universality",
    ),
    "erase_coupled_scope": (
        "    coupled_domain_excludes = m % 6 != 0",
        "    coupled_domain_excludes = m % 2 != 0",
        "C4 unrestricted modulus 2",
    ),
}


def main() -> int:
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "output" / "mutations"
    out.mkdir(parents=True, exist_ok=True)
    source = (HERE / "repair_check.py").read_text()
    rows: dict[str, object] = {}
    all_killed = True
    for name, (old, new, wanted) in MUTATIONS.items():
        count = source.count(old)
        if count != 1:
            rows[name] = {"killed": False, "reason": f"anchor count {count}"}
            print(f"[FAIL] {name}: anchor count {count}")
            all_killed = False
            continue
        cell = out / name
        cell.mkdir(parents=True, exist_ok=True)
        mutant = cell / "repair_check.py"
        mutant.write_text(source.replace(old, new))
        proc = subprocess.run([sys.executable, str(mutant), str(cell / "output")],
                              text=True, capture_output=True, check=False)
        text = proc.stdout + proc.stderr
        (cell / "console.log").write_text(text)
        killed = proc.returncode != 0 and f"[FAIL] {wanted}" in text
        rows[name] = {"returncode": proc.returncode, "killed": killed,
                      "wanted_failure": wanted}
        all_killed &= killed
        print(f"[{'PASS' if killed else 'FAIL'}] mutation {name}: "
              f"rc={proc.returncode}, wanted={wanted}")
    report = {"mutants": rows, "all_mutants_killed": all_killed}
    target = out / "repair_mutation_audit.json"
    target.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print("RESULT " + ("PASS" if all_killed else "FAIL"))
    return 0 if all_killed else 1


if __name__ == "__main__":
    raise SystemExit(main())
