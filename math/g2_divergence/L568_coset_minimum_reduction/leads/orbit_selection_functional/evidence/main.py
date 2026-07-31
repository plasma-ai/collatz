"""Evidence entry point: the completion-reading selector batteries.

Runs, in order, with real exit codes:

  orbit_selection.py       the main certificate at the recorded rungs
                           (the relation, the score, the (19,12) zero
                           sublevel, the collision and sign-site rows,
                           the F7 integer corner sign);
  independent_recurrence.py a separately implemented recurrence/carriage
                           replay of every recorded number;
  theorem_sweep.py         the phase and completion identities over
                           every odd conductor up to 63;
  mutation_audit.py        seven content mutations of the main driver,
                           each of which must die -- including the
                           truncated-constant F7 control, whose
                           deliberate 79/50 surrogate must flip its
                           designated check.

Exits 0 iff all four exit 0.  Stdlib only; exact integers; the only
corner sign decision is an integer power comparison.
"""

import argparse
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output-dir", default=None)
    args = ap.parse_args()
    out = args.output_dir
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")

    def sub(name):
        if not out:
            return []
        d = os.path.join(out, name)
        os.makedirs(d, exist_ok=True)
        return ["--output-dir", d]

    jobs = [
        ["orbit_selection.py"] + sub("main"),
        ["independent_recurrence.py"] + sub("independent"),
        ["theorem_sweep.py", "--max-d", "63"] + sub("theorem_sweep"),
        ["mutation_audit.py", "--python", sys.executable,
         "--driver", os.path.join(HERE, "orbit_selection.py")]
        + sub("mutations"),
    ]
    failed = []
    for job in jobs:
        cmd = [sys.executable, os.path.join(HERE, job[0])] + job[1:]
        print(f"== running {job[0]} ==", flush=True)
        rc = subprocess.run(cmd, env=env).returncode
        print(f"== {job[0]} exit {rc} ==", flush=True)
        if rc != 0:
            failed.append(job[0])
    status = "PASS" if not failed else "FAIL"
    print(f"\nORBIT-SELECTION EVIDENCE: {status} drivers=4 "
          f"failed={failed if failed else 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
