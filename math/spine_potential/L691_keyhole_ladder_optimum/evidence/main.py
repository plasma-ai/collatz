"""Evidence entry point for L691 (the exact keyhole ladder optimum).

The claim's machine checks are the rigidity lead's Question-3 certificates;
this dispatcher runs them in place, with real exit codes:

  keyhole_ladder_rigidity/evidence/question3_sharp.py          the L*
      optimum and the anchor-free closed form, exhaustive at the stated
      moduli, spine containment printed row by row;
  keyhole_ladder_rigidity/evidence/question3_impossibility.py  the
      impossibility census behind clause (i).

Exits 0 iff both exit 0.  Stdlib only; exact integers.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def repo_root() -> str:
    d = HERE
    while d != os.path.dirname(d):
        if os.path.exists(os.path.join(d, "math", "lemmas.md")):
            return d
        d = os.path.dirname(d)
    raise SystemExit("repo root with math/lemmas.md not found")


def main() -> int:
    lead = os.path.join(repo_root(), "math", "spine_potential",
                        "L315_reaching_one_iff_kills", "leads",
                        "keyhole_ladder_rigidity", "evidence")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    failed = []
    for name in ("question3_sharp.py", "question3_impossibility.py"):
        print(f"== running keyhole_ladder_rigidity/evidence/{name} ==",
              flush=True)
        rc = subprocess.run([sys.executable, os.path.join(lead, name)],
                            cwd=lead, env=env).returncode
        print(f"== {name} exit {rc} ==", flush=True)
        if rc != 0:
            failed.append(name)
    status = "PASS" if not failed else "FAIL"
    print(f"\nL691 EVIDENCE: {status} drivers=2 "
          f"failed={failed if failed else 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
