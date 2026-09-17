#!/usr/bin/env python3
"""Mutation audit for the tape_weld_dichotomy evidence leg (ruling (iv)).

Each mutation is applied to a SCRATCH COPY of a checker beside this driver
-- the originals are never touched -- and the audit requires the mutated leg to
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
    # claim the seed-1 numerator is a unit (it is D)
    "seed1_unit": (
        "weld_dichotomy.py",
        "good = (1 < D < (1 << A)) and X == D and gcd(X, D) == D",
        "good = (1 < D < (1 << A)) and X == D and gcd(X, D) == 1",
        "(d) seed-1 prefix",
    ),
    # inflate the principal orbit's minimum, killing the run bound
    "band_run_zmax": (
        "band_run_route.py",
        "    zmax_principal = D.bit_length() - 1          # floor(log2 D), m(C) = 1",
        "    zmax_principal = D.bit_length() - 40         # floor(log2 D), m(C) = 1",
        "N3(i) the principal-orbit",
    ),
    # flip the coherence twist's sign
    "coherence_sign": (
        "lane_closure.py",
        "        rhs = (-twist) * numerator(wb, A2, K2) % mod",
        "        rhs = twist * numerator(wb, A2, K2) % mod",
        "N4(ii) coherence",
    ),
    # invert the omitted rule's target bit
    "omitted_target_bit": (
        "repair_checks.py",
        "        target = w0",
        "        target = 1 - w0",
        "R2 omitted rule",
    ),
    # delete the nonnegative tail term in the repaired finite-prefix identity
    "tail_identity": (
        "repair_checks.py",
        "                        rhs = pow3(c) * P * (1 + Eprime) + P * tail",
        "                        rhs = pow3(c) * P * (1 + Eprime) - P * tail",
        "R4 finite-prefix identity",
    ),
    # swap the governing orbit back to orbit(b) -- the sign defect itself
    "band_sign_swap": (
        "lift_freedom_and_band_sign.py",
        "    mb, mnb = orbit_min(b, D), orbit_min(-b, D)",
        "    mb, mnb = orbit_min(-b, D), orbit_min(b, D)",
        "S1 z_max(+b/D)",
    ),
    # break the freedom construction's modular inverse
    "freedom_inverse": (
        "lift_freedom_and_band_sign.py",
        "inv = pow((1 << A) % D, -1, D)",
        "inv = 1",
        "F1 (A,K)=(8,5)",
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
