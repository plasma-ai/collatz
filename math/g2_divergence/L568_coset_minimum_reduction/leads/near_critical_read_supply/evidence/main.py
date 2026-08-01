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
                                 must move measured content and die;
  upcrossing_gate.py             the gate-sieve battery (clauses 6-7):
                                 Theorem U dictionary/count, the ZU
                                 witness grid, the (84,53) four-cell
                                 pins, the exhaustive (19,12) census;
  independent_gate_verify.py     the sieve's shared-nothing replay;
  gate_family_obstructions.py    the collapse equivalences' exact
                                 ray/counterledger certificates
                                 (clause 6(c)-(d));
  gate_mutation_controls.py      seven planted sieve mutations, each
                                 measured to move content and die;
  read_supply_density.py         the clause-8 closed form and the
                                 (19,12) read-kind split (clause 8(d));
  cap_bound.py                   the supply cap at all 67 near-critical
                                 rungs with K <= 3000 (clause 8(b));
  supply_cap_replay.py           independent third-pass replay of the
                                 closed form (brute force, the clause-2
                                 table at three rungs) and the cap.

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
    ("near_critical_rungs.py", "--out"),
    ("lowest_endpoint_census.py", "--out"),
    ("mandatory_visit_census.py", "--out"),
    ("independent_boundary_verify.py", "--out"),
    ("mutation_controls.py", "--out"),
    ("upcrossing_gate.py", "--output-dir"),
    ("independent_gate_verify.py", "--output-dir"),
    ("gate_family_obstructions.py", "--output-dir"),
    ("gate_mutation_controls.py", "--output-dir"),
    ("read_supply_density.py", None),
    ("cap_bound.py", None),
    ("supply_cap_replay.py", None),
]


def main():
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    failed = []
    for name, flag in DRIVERS:
        cmd = [sys.executable, os.path.join(HERE, name)]
        if flag is not None:
            out_dir = os.path.join(OUT, name.rsplit(".", 1)[0])
            os.makedirs(out_dir, exist_ok=True)
            cmd += [flag, out_dir]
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
