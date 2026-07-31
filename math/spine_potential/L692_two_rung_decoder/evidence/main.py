"""Evidence entry point for L692 (the sharp two-rung decoder).

The claim's machine checks are the shell-rendering lead's decoder
certificates; this dispatcher runs them in place, with real exit codes:

  keyhole_shell_rendering/evidence/renderings_main.py           the decoder
      partition rows across the pinned spine list, exhaustive at the
      stated heights, plus the rendering rows that consume them;
  keyhole_shell_rendering/evidence/renderings_independent.py    the
      separately implemented replay;
  keyhole_shell_rendering/evidence/renderings_mutations.py      and
  keyhole_shell_rendering/evidence/renderings_independent_mutations.py
      the two planted-mutation audits, which must fail closed.

Exits 0 iff all four exit 0.  Stdlib only; exact integers.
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
                        "keyhole_shell_rendering", "evidence")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    failed = []
    for name in ("renderings_main.py", "renderings_independent.py",
                 "renderings_mutations.py",
                 "renderings_independent_mutations.py"):
        print(f"== running keyhole_shell_rendering/evidence/{name} ==",
              flush=True)
        rc = subprocess.run([sys.executable, os.path.join(lead, name)],
                            cwd=lead, env=env).returncode
        print(f"== {name} exit {rc} ==", flush=True)
        if rc != 0:
            failed.append(name)
    status = "PASS" if not failed else "FAIL"
    print(f"\nL692 EVIDENCE: {status} drivers=4 "
          f"failed={failed if failed else 'none'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
