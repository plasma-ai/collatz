"""Evidence entry point for L693 (bare-spine fiber enumeration).

The claim's machine checks are the bare-spine lead's reconstruction
certificates; this dispatcher runs them in place, with real exit codes:

  bare_spine_composition/evidence/main.py               the 26-check
      bare-spine certificate: lift-filter exactness, validity,
      stabilization and fibers, exhaustive through 2^19;
  bare_spine_composition/evidence/independent_check.py  the
      shared-nothing group check (108157 groups, zero mismatches).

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
    for name in ("main.py", "independent_check.py"):
        print(f"== running bare_spine_composition/evidence/{name} ==",
              flush=True)
        rc = subprocess.run([sys.executable, os.path.join(lead, name)],
                            cwd=lead, env=env).returncode
        print(f"== {name} exit {rc} ==", flush=True)
        if rc != 0:
            failed.append(name)
    status = "PASS" if not failed else "FAIL"
    print(f"\nL693 EVIDENCE: {status} drivers=2 "
          f"failed={failed if failed else 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
