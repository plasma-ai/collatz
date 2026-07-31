#!/usr/bin/env python3
"""Aggregating entry point for the AP-ramp candidate-proof evidence.

Runs the four probe legs under util/ and fails if any fails:

  probe.py              -- the a=1,b=2,g=1 collapse identity, q-difference
                           relation, and tail transports through 4096 bits,
                           with the z=1 Pade valuation harness and its
                           built-in mutation controls;
  deep_probe.py         -- the 1<=a,b,g<=4 collapse grid (64 cases, 1024
                           bits), 28 integer-form constructions at the
                           actual ramp arguments with exact valuations
                           against the derivation's formula (7), and the
                           beta=0 window mutation that must LOSE the
                           height race;
  audit_forms.py        -- independently coded direct-I_n seam check (15
                           forms) and exact finite regrouping (4 triples);
  literature_window.py  -- the AMV Theorem 5.1 delta=1/2 window instance
                           check cited by literature.md.

It then runs the growing-gap two-value extension's battery beside this
file:

  growing_gap_theta_check.py -- the R1 identity/certificate/membership/
                                boundary/silence checks (exact integer
                                and rational arithmetic, stdlib only);
                                all-green is its printed FAILURES=0
                                line, preserved with its JSON under
                                output/.

Each leg writes its JSON to output/ and exits nonzero on any failed
integrity assertion; this entry point propagates the first failure.
Expected runtime: under a minute (exact integer/fraction arithmetic).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEGS = [
    "probe.py",
    "deep_probe.py",
    "audit_forms.py",
    "literature_window.py",
]


def main() -> int:
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    for leg in LEGS:
        result_path = out / (Path(leg).stem + ".json")
        cmd = [
            sys.executable,
            str(HERE / "util" / leg),
            "--output",
            str(result_path),
        ]
        print(f"== {leg}", flush=True)
        rc = subprocess.run(cmd, stdout=subprocess.DEVNULL).returncode
        if rc != 0:
            print(f"FAIL: {leg} exited {rc}", file=sys.stderr)
            return 1
        print(f"ok: {leg} -> {result_path.name}")
    leg = "growing_gap_theta_check.py"
    result_path = out / "growing_gap_theta_results.json"
    print(f"== {leg}", flush=True)
    proc = subprocess.run(
        [sys.executable, leg, str(Path("output") / result_path.name)],
        cwd=HERE,
        stdout=subprocess.PIPE,
        text=True,
    )
    (out / "growing_gap_theta_run.log").write_text(proc.stdout)
    if proc.returncode != 0 or "FAILURES=0" not in proc.stdout:
        print(f"FAIL: {leg} exited {proc.returncode} or is not all-green",
              file=sys.stderr)
        return 1
    print(f"ok: {leg} -> {result_path.name}")
    print("all legs green")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
