#!/usr/bin/env python3
"""Evidence entry point: the near-critical read supply batteries.

Runs, in order, with real exit codes and required verdict lines:

  near_critical_rungs.py         the CV1-clean cofinality leg: exact
                                 convergent certificates, the exhaustive
                                 coprime K <= 1000 enumeration (fifteen
                                 cells), near-criticality in exact
                                 integers;
  lowest_endpoint_census.py      the class theorem battery: the (h,B,j)
                                 biconditional, the converse and
                                 multiplicity, the exact rung counts at
                                 (84,53)/(233,147), the x = 2D-1
                                 witnesses, the exponent-window
                                 fractions;
  mandatory_visit_census.py      the thread family under BOTH
                                 quantifiers, the boundary-ray rows, the
                                 quantifier-splitting pins, every orbit
                                 run to 1;
  independent_boundary_verify.py the no-import replay: recomputes the
                                 deciding facts from the statements
                                 alone;
  mutation_controls.py           five planted mutations, each of which
                                 must move measured content and die.

Exits 0 iff every driver exits 0 and prints its VERDICT: PASS line.
Stdlib only; exact integers decide every verdict.  Outputs land under
evidence/output/ (regenerate-on-demand, never committed).
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output")

DRIVERS = [
    "near_critical_rungs.py",
    "lowest_endpoint_census.py",
    "mandatory_visit_census.py",
    "independent_boundary_verify.py",
    "mutation_controls.py",
]


def main():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    failed = []
    for name in DRIVERS:
        out_dir = os.path.join(OUT, name.rsplit(".", 1)[0])
        os.makedirs(out_dir, exist_ok=True)
        cmd = [sys.executable, os.path.join(HERE, name), "--out", out_dir]
        print(f"== running {name} ==", flush=True)
        proc = subprocess.run(cmd, env=env, text=True,
                              stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
        sys.stdout.write(proc.stdout)
        ok = proc.returncode == 0 and "VERDICT: PASS" in proc.stdout
        print(f"== {name} exit {proc.returncode} "
              f"verdict={'seen' if ok else 'MISSING'} ==", flush=True)
        if not ok:
            failed.append(name)
    status = "PASS" if not failed else "FAIL"
    print(f"\nNEAR-CRITICAL READ SUPPLY EVIDENCE: {status} "
          f"drivers={len(DRIVERS)} failed={failed if failed else 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
