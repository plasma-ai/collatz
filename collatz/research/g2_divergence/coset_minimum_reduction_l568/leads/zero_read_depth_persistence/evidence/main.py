#!/usr/bin/env python3
# evidence: full
"""Evidence entry point: the zero-read depth persistence batteries.

Runs, in order, with real exit codes:

  depth_census.py       the primary battery, four legs: the exhaustive
                        depth census at depths 3-6 with the ambient
                        zero-read column, the C5 boundary-ray rows, the
                        mandatory-visit family tie with the all-visits
                        recount, the exhaustive (19,12) scope scan tied
                        to the corpus clause-10 census, and the gap<=6
                        classification with the set equality, the
                        measured converse, its minimal rung covers, and
                        an independent hostile rectangle;
  own_depth_law.py      independent re-derivation of the census and the
                        boundary ray (own factorization, own
                        Pohlig-Hellman, own CRT merge);
  own_read_free_classification.py
                        independent re-derivation of the eligibility
                        identity, the 1968-parameter family, the set
                        equality and the attrition split;
  own_scope_probe.py    independent confirmation of the lowest-endpoint
                        lemma, the spine table, and the (84,53) witness;
  cv_converse_theorem.py
                        clause 2a: the forced-endpoint identity
                        B_s = (Du - X_0)/2^b, the 49/31 split, the
                        exhaustive family accounting, the u = 0 branch
                        recovering clause 1's direction;
  cv_top_endpoint.py    clause 2b: the top-endpoint parity criterion,
                        the six-rung predicted/actual table, and the
                        one-conductor capstone;
  mutation_controls.py  seven named mutations on the primary battery,
                        each of which must die (--skip-baseline: the
                        fresh full run above IS the baseline).

The primary battery and the three own_* probes are independent
implementations: every advertised number is computed by both sides; the
two cv_* drivers carry clauses 2a/2b (the proved converse) with their
own exhaustive sweeps.  Exits 0 iff all seven exit 0.  Stdlib only;
exact integers throughout; no floating-point value decides any verdict.
"""

import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

LEGS = [
    ("depth_census.py", ["--leg", "all"], "RESOLVE DEPTH BATTERY: PASS"),
    ("own_depth_law.py", [], "OWN DEPTH RE-DERIVATION: PASS"),
    ("own_read_free_classification.py", [],
     "OWN READ-FREE CLASSIFICATION: PASS"),
    ("own_scope_probe.py", [], "OWN SCOPE PROBE: PASS"),
    ("cv_converse_theorem.py", ["c", "account", "u0"], "VERDICT: PASS"),
    ("cv_top_endpoint.py", ["cp", "family", "capstone"], "VERDICT: PASS"),
    ("mutation_controls.py", ["--skip-baseline"],
     "DEPTH MUTATION CONTROLS: PASS"),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", default=None)
    args = ap.parse_args()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    failed = []
    for name, extra, marker in LEGS:
        cmd = [sys.executable, os.path.join(HERE, name)] + extra
        if (args.output_dir and name != "mutation_controls.py"
                and not name.startswith("cv_")):
            os.makedirs(args.output_dir, exist_ok=True)
            cmd += ["--out", os.path.join(
                args.output_dir, name.rsplit(".", 1)[0] + ".json")]
        print(f"== running {name} ==", flush=True)
        proc = subprocess.run(cmd, env=env, text=True,
                              stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT)
        sys.stdout.write(proc.stdout)
        ok = proc.returncode == 0 and marker in proc.stdout
        print(f"== {name} exit {proc.returncode} "
              f"marker={'seen' if ok else 'MISSING'} ==", flush=True)
        if not ok:
            failed.append(name)
    status = "PASS" if not failed else "FAIL"
    print(f"\nZERO-READ DEPTH PERSISTENCE EVIDENCE: {status} "
          f"legs={len(LEGS)} failed={failed if failed else 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
