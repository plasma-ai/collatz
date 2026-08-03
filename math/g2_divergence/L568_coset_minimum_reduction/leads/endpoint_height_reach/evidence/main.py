"""Evidence entry point: the endpoint-height reach batteries.

Runs, in order, with real exit codes:

  battery.py            the exact rung battery: endpoint forcing, the
                        height collar, reach, incomparability, the
                        forced/free dichotomy, the zone census, and the
                        read-set/windowed-minimum identity in its correct
                        boundary form with the counterexample cells pinned;
  rung_scale_census.py  window continuity of T (mandatory dyadic visits)
                        and the exhaustive rung-scale read-law census at
                        (19,12) with the documented stride at (27,17) and
                        the witness end-to-end rows;
  cv_new.py             clause 12's coordinate: Lemma (a) (the one-division
                        carry orbit), the general-endpoint head formula
                        (b) with the eps bound, the endpoint-uniform
                        parity law (c), the interval decomposition (e),
                        and the lowest-vs-any-endpoint gap table;
  cv_gap_converse.py    clause 12(d): the eps=0 threshold extension and
                        the eps>=1 escape, with the strip sub-fact;
  cv_family2.py         the strip form's vacuity on the 12-bit-head
                        audit family (81 cells with 2^v L > D, zero
                        strip hits), recorded so nobody retries it there;
  mutation_controls.py  five named mutations (threshold, readability clip,
                        truncated F7 constant, endpoint sign, strict
                        up-step bound), each of which must die.

Exits 0 iff all six exit 0.  Stdlib only; exact integers throughout; no
floating-point value and no logarithm call decides any verdict.
"""

import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

DRIVERS = ["battery.py", "rung_scale_census.py", "cv_new.py",
           "cv_gap_converse.py", "cv_family2.py", "mutation_controls.py"]

EXTRA_ARGS = {"cv_new.py": ["k", "g", "i", "gap"],
              "cv_gap_converse.py": ["t", "family"],
              "cv_family2.py": []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", default=None)
    args = ap.parse_args()
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    failed = []
    for name in DRIVERS:
        cmd = [sys.executable, os.path.join(HERE, name)]
        cmd += EXTRA_ARGS.get(name, [])
        # rung_scale_census.py prints its certificate; battery.py and
        # mutation_controls.py also write one when asked; the cv_* drivers
        # print their check ledgers and take section args only
        if (args.output_dir and name != "rung_scale_census.py"
                and not name.startswith("cv_")):
            sub = os.path.join(args.output_dir, name.rsplit(".", 1)[0])
            os.makedirs(sub, exist_ok=True)
            cmd += ["--output-dir", sub]
        print(f"== running {name} ==", flush=True)
        rc = subprocess.run(cmd, env=env).returncode
        print(f"== {name} exit {rc} ==", flush=True)
        if rc != 0:
            failed.append(name)
    status = "PASS" if not failed else "FAIL"
    print(f"\nENDPOINT-HEIGHT EVIDENCE: {status} drivers={len(DRIVERS)} "
          f"failed={failed if failed else 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
