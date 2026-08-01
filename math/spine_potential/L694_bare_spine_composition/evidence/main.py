"""Evidence entry point for L694 (the conditional bare-spine composition).

The claim's machine checks are the bare-spine lead's composition
certificates; this dispatcher runs them in place, with real exit codes:

  bare_spine_composition/evidence/spine_existence.py  the L(6) battery:
      two independent regenerations of the spine, per-pair (LC) and
      spread checks, first-rung caps, Q-spectrum witnesses (32 checks);
  bare_spine_composition/evidence/main.py             the 26-check
      bare-spine certificate carrying the composed-predicate legs and
      the -6/-5 H1 split witness.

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
                        "bare_spine_composition", "evidence")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    failed = []
    for name, extra in (
        ("spine_existence.py",
         ["--output-dir", os.path.join(lead, "output", "spine_existence")]),
        ("main.py", []),
    ):
        print(f"== running bare_spine_composition/evidence/{name} ==",
              flush=True)
        rc = subprocess.run([sys.executable, os.path.join(lead, name)]
                            + extra, cwd=lead, env=env).returncode
        print(f"== {name} exit {rc} ==", flush=True)
        if rc != 0:
            failed.append(name)
    status = "PASS" if not failed else "FAIL"
    print(f"\nL694 EVIDENCE: {status} drivers=2 "
          f"failed={failed if failed else 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
